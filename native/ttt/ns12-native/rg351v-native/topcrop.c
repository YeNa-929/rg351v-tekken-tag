#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>

void glViewport(int x, int y, int w, int h) {
    static void (*real_viewport)(int,int,int,int);
    static int crop = -1;
    static unsigned logs;
    if (!real_viewport) real_viewport = dlsym(RTLD_NEXT,"glViewport");
    if (!real_viewport) { fprintf(stderr,"[TOPCROP] glViewport unavailable\n"); abort(); }
    if (crop < 0) {
        FILE *f = fopen("/storage/ttt/ns12-native/rg351v-native/topcrop-pixels", "r");
        crop = 0;
        if (f) { int n; if (fscanf(f,"%d",&n)==1 && n>=0 && n<=96) crop=n; fclose(f); }
    }
    int new_h=h;
    if (x==0 && y==0 && w==640 && h==480 && crop>0)
        new_h=(h*h+(h-crop)/2)/(h-crop);
    real_viewport(x,y,w,new_h);
    if (logs++<4) {
        void (*get)(unsigned,int*)=dlsym(RTLD_NEXT,"glGetIntegerv");
        int actual[4]={-1,-1,-1,-1};
        if (get) get(0x0ba2,actual); /* GL_VIEWPORT */
        fprintf(stderr,"[TOPCROP] crop=%d original=%d,%d %dx%d requested=%dx%d actual=%d,%d %dx%d\n",crop,x,y,w,h,w,new_h,actual[0],actual[1],actual[2],actual[3]);
    }
}
