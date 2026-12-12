import ctypes as c
import json
import pathlib
import struct
import sys
import time

core_file, session_dir = sys.argv[1:3]
session = pathlib.Path(session_dir)
session.mkdir(parents=True, exist_ok=True)
finish = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
core = c.CDLL(core_file)
settings = {b"mame_current_skip_gameinfo": b"enabled",
            b"mame_current_skip_nagscreen": b"enabled",
            b"mame_current_frame_skip": b"0",
            b"mame_current_sample_rate": b"48000Hz",
            b"mame_current_multithreading": b"disabled"}
system = b"/storage/roms/bios"
save = bytes(session)
pixel_format = 0
frame = 0
captures = {}
checkpoints = set(range(300, finish+1, 150))
buttons = {2: (650,950,1250), 3: (710,1010,1310), 8: range(1080, 2010, 90), 0: range(1110, 2010, 90), 9: range(1140, 2010, 90), 7: (1190, 1340, 1490, 1640)}

class Variable(c.Structure):
    _fields_ = [("key",c.c_char_p),("value",c.c_char_p)]
class Game(c.Structure):
    _fields_ = [("path",c.c_char_p),("data",c.c_void_p),("size",c.c_size_t),("meta",c.c_char_p)]

@c.CFUNCTYPE(None,c.c_int,c.c_char_p)
def quiet(level, msg):
    if level >= 3 and msg:
        captures["error_template"] = msg.decode(errors="replace")

@c.CFUNCTYPE(c.c_bool,c.c_uint,c.c_void_p)
def environment(cmd, data):
    global pixel_format
    if cmd == 27:
        c.cast(data,c.POINTER(c.c_void_p))[0] = c.cast(quiet,c.c_void_p)
    elif cmd in (9,30,31):
        c.cast(data,c.POINTER(c.c_char_p))[0] = {9:system,30:b"/storage/ttt",31:save}[cmd]
    elif cmd == 10:
        pixel_format = c.cast(data,c.POINTER(c.c_int))[0]
    elif cmd == 15:
        var=c.cast(data,c.POINTER(Variable)).contents
        var.value=settings.get(var.key)
        return bool(var.value)
    elif cmd in (3,17):
        c.cast(data,c.POINTER(c.c_bool))[0] = cmd == 3
    elif cmd not in (1,11,16,32,37):
        return False
    return True

@c.CFUNCTYPE(None,c.c_void_p,c.c_uint,c.c_uint,c.c_size_t)
def video(data,w,h,pitch):
    if data and frame in checkpoints and 0 < w <= 1024 and 0 < h <= 768:
        captures[frame]=(w,h,pitch,pixel_format,c.string_at(data,pitch*h))

@c.CFUNCTYPE(None,c.c_int16,c.c_int16)
def sample(left,right): pass

@c.CFUNCTYPE(c.c_size_t,c.c_void_p,c.c_size_t)
def audio(data,n): return n

@c.CFUNCTYPE(None)
def poll(): pass

@c.CFUNCTYPE(c.c_int16,c.c_uint,c.c_uint,c.c_uint,c.c_uint)
def input_state(port,device,index,id):
    return int(port==0 and device==1 and any(0 <= frame-n < 12 for n in buttons.get(id,())))

for name, callback in (("environment",environment),("video_refresh",video),
                       ("audio_sample",sample),("audio_sample_batch",audio),
                       ("input_poll",poll),("input_state",input_state)):
    getattr(core,"retro_set_"+name)(callback)
core.retro_init()
core.retro_load_game.argtypes=[c.POINTER(Game)]
core.retro_load_game.restype=c.c_bool
assert core.retro_load_game(c.byref(Game(b"/storage/ttt/tektagt.zip",None,0,None)))
last=time.monotonic()
times={}
for frame in range(1,finish+1):
    core.retro_run()
    if frame % 150 == 0:
        now=time.monotonic()
        times[frame]=round(now-last,3)
        print(frame,times[frame],flush=True)
        last=now
(session/"times.json").write_text(json.dumps(times))
for index, shot in captures.items():
    if not isinstance(index,int): continue
    w,h,pitch,fmt,raw=shot
    out=bytearray()
    for y in range(h):
        line=raw[pitch*y:pitch*(y+1)]
        if fmt==1:
            for pos in range(0,4*w,4):
                b,g,r,_=line[pos:pos+4]
                out.extend((r,g,b))
        else:
            for (value,) in struct.iter_unpack("<H",line[:2*w]):
                if fmt==2:
                    out.extend(((value>>11)*255//31,((value>>5)&63)*255//63,(value&31)*255//31))
                else:
                    out.extend((((value>>10)&31)*255//31,((value>>5)&31)*255//31,(value&31)*255//31))
    (session/f"{index}.ppm").write_bytes(f"P6\n{w} {h}\n255\n".encode()+out)
core.retro_unload_game()
core.retro_deinit()
