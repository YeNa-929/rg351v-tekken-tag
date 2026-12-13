#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdint.h>
#include <errno.h>
#include <string.h>
typedef void *P;
typedef int I;
typedef unsigned int U;
#define LOG(...) do { fprintf(stderr,"[TRACE] "); fprintf(stderr,__VA_ARGS__); fputc('\n',stderr); fflush(stderr); } while(0)
static void *next(const char *name) {
    void *p=dlsym(RTLD_NEXT,name); Dl_info info;
    if(p && dladdr(p,&info)) LOG("%s -> %s",name,info.dli_fname);
    else if(!p) LOG("MISSING %s",name);
    return p;
}
static I err(void) {
    I (*f)(void)=dlsym(RTLD_NEXT,"eglGetError");
    return f?f():-1;
}
static void attrs(const char *name,const I *a) {
    if(!a) { LOG("%s attrs=NULL",name); return; }
    fprintf(stderr,"[TRACE] %s attrs:",name);
    for(int i=0;i<24 && a[2*i]!=0x3038;i++) fprintf(stderr," %04x=%x",(U)a[2*i],(U)a[2*i+1]);
    fputc('\n',stderr); fflush(stderr);
}
P eglGetDisplay(P native) {
    P (*f)(P)=next("eglGetDisplay"); if(!f)return 0;
    P r=f(native); I e=r?0x3000:err(); LOG("eglGetDisplay native=%p ret=%p error=%04x",native,r,(U)e); return r;
}
U eglInitialize(P d,I *ma,I *mi) {
    U (*f)(P,I*,I*)=next("eglInitialize"); if(!f)return 0;
    U r=f(d,ma,mi); I e=r?0x3000:err(); LOG("eglInitialize ret=%u error=%04x",r,(U)e); return r;
}
U eglBindAPI(U a) {
    U (*f)(U)=next("eglBindAPI"); if(!f)return 0;
    U r=f(a); I e=r?0x3000:err(); LOG("eglBindAPI api=%04x ret=%u error=%04x",a,r,(U)e); return r;
}
U eglChooseConfig(P d,const I *a,P *c,I size,I *n) {
    U (*f)(P,const I*,P*,I,I*)=next("eglChooseConfig"); if(!f)return 0;
    attrs("eglChooseConfig",a); U r=f(d,a,c,size,n); I e=r?0x3000:err();
    LOG("eglChooseConfig ret=%u count=%d config=%p error=%04x",r,r&&n?*n:-1,r&&c&&n&&*n>0&&size>0?c[0]:0,(U)e);
    if(r&&c&&n&&*n>0&&size>0) {
        U (*get)(P,P,I,I*)=dlsym(RTLD_NEXT,"eglGetConfigAttrib");
        if(get) { I visual=-1,surface=-1,render=-1; get(d,c[0],0x302e,&visual); get(d,c[0],0x3033,&surface); get(d,c[0],0x3040,&render); LOG("config visual=%08x surface=%04x renderable=%04x",(U)visual,(U)surface,(U)render); }
    }
    return r;
}
P eglCreateContext(P d,P c,P share,const I *a) {
    P (*f)(P,P,P,const I*)=next("eglCreateContext"); if(!f)return 0;
    attrs("eglCreateContext",a); P r=f(d,c,share,a); I e=r?0x3000:err(); LOG("eglCreateContext config=%p ret=%p error=%04x",c,r,(U)e); return r;
}
P eglCreateWindowSurface(P d,P c,P win,const I *a) {
    P (*f)(P,P,P,const I*)=next("eglCreateWindowSurface"); if(!f)return 0;
    attrs("eglCreateWindowSurface",a); P r=f(d,c,win,a); I e=r?0x3000:err(); LOG("eglCreateWindowSurface config=%p original_window=%p ret=%p error=%04x",c,win,r,(U)e); return r;
}
U eglMakeCurrent(P d,P draw,P read,P ctx) {
    U (*f)(P,P,P,P)=next("eglMakeCurrent"); if(!f)return 0;
    U r=f(d,draw,read,ctx); I e=r?0x3000:err(); LOG("eglMakeCurrent ret=%u error=%04x",r,(U)e); return r;
}
P gbm_surface_create(P dev,U w,U h,U format,U flags) {
    P (*f)(P,U,U,U,U)=next("gbm_surface_create"); if(!f)return 0;
    P r=f(dev,w,h,format,flags); if(!r && (flags & 0x10u)) { flags &= ~0x10u; LOG("GBM retry flags=%x",flags); r=f(dev,w,h,format,flags); } int e=errno; LOG("gbm_surface_create %ux%u format=%08x flags=%x ret=%p errno=%d",w,h,format,flags,r,r?0:e); errno=e; return r;
}
U eglSwapBuffers(P d,P s) {
    static U (*f)(P,P); static unsigned count;
    if(!f)f=next("eglSwapBuffers"); if(!f)return 0;
    U r=f(d,s); if(count++<3) { I e=r?0x3000:err(); LOG("eglSwapBuffers ret=%u error=%04x",r,(U)e); } return r;
}
#include <stdlib.h>
#include <fcntl.h>
#include <stdarg.h>
static const char *profile_path(const char *path) {
    const char *p = getenv("RG351V_PAD_PROFILE");
    if (p && path && !strcmp(path, "/userdata/system/e2m-pads/1209_3100.cfg")) {
        LOG("RG351V profile: %s", p); return p;
    }
    return path;
}
FILE *fopen(const char *p, const char *m) {
    static FILE *(*f)(const char *, const char *);
    if (!f) f = dlsym(RTLD_NEXT, "fopen");
    if (!f) { errno=ENOSYS; return NULL; }
    return f(profile_path(p), m);
}
FILE *fopen64(const char *p, const char *m) {
    static FILE *(*f)(const char *, const char *);
    if (!f) f = dlsym(RTLD_NEXT, "fopen64");
    if (!f) { errno=ENOSYS; return NULL; }
    return f(profile_path(p), m);
}
int open(const char *p, int flags, ...) {
    static int (*f)(const char *, int, ...);
    if (!f) f = dlsym(RTLD_NEXT, "open");
    if (!f) { errno=ENOSYS; return -1; }
    const char *skip = getenv("RG351V_IGNORE_KEYBOARD");
    if (skip && *skip && p && !strcmp(p, skip)) {
        errno=ENOENT; return -1;
    }
    if ((flags & O_CREAT) || ((flags & O_TMPFILE) == O_TMPFILE)) {
        va_list ap; va_start(ap, flags); int mode=va_arg(ap,int); va_end(ap);
        return f(p,flags,mode);
    }
    return f(p,flags);
}
