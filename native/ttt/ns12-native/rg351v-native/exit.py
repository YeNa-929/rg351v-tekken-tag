#!/usr/bin/env python3
import os, sys, glob, struct, subprocess, selectors, signal, time
from pathlib import Path
EVENT=struct.Struct('@llHHi')
NAME='OpenSimHardware OSH PB Controller'
stop=False

def request_stop(*_):
    global stop
    stop=True

def main():
    signal.signal(signal.SIGTERM, request_stop)
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGHUP, request_stop)
    pad=None
    for path in glob.glob('/sys/class/input/event*'):
        try:
            if (Path(path)/'device/name').read_text().strip()==NAME:
                pad='/dev/input/'+Path(path).name
                break
        except OSError:
            pass
    if not pad:
        print('RG351V controller not found; refusing to start without exit hotkey',flush=True)
        return 2
    fd=os.open(pad,os.O_RDONLY|os.O_NONBLOCK)
    selector=selectors.DefaultSelector()
    selector.register(fd,selectors.EVENT_READ)
    child=None
    down=set(); first=None; armed=True
    try:
        print('Exit hotkey monitoring '+pad,flush=True)
        child=subprocess.Popen(sys.argv[1:],start_new_session=True)
        while child.poll() is None and not stop:
            for _,_ in selector.select(0.10):
                try: data=os.read(fd,EVENT.size*64)
                except BlockingIOError: continue
                if not data: return 3
                for _,_,etype,code,value in EVENT.iter_unpack(data):
                    if etype!=1 or code not in (314,315) or value not in (0,1): continue
                    if value: down.add(code)
                    else: down.discard(code)
                    if not down: armed=True
                    if down=={314,315} and armed:
                        armed=False
                        now=time.monotonic()
                        if first is not None and now-first<=2.0:
                            print('Exit hotkey confirmed',flush=True)
                            return 0
                        first=now
                        print('Exit hotkey first press',flush=True)
        return child.returncode or 0 if not stop else 0
    finally:
        if child is not None and child.poll() is None:
            try: os.killpg(child.pid,signal.SIGTERM)
            except ProcessLookupError: pass
            try: child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                try: os.killpg(child.pid,signal.SIGKILL)
                except ProcessLookupError: pass
                child.wait()
        selector.close(); os.close(fd)
if __name__=='__main__': sys.exit(main())
