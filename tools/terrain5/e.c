// Running water wears gullies into a height map, in place. e <file> N M drops
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static unsigned S=5;static float rn(){S=S*1664525u+1013904223u;return (S>>8)/16777216.f;}
#define A(i,j) h[(long)(j)*N+(i)]
int main(int c,char**v){int N=atoi(v[2]),M=atoi(v[3]),dr=atoi(v[4]);float*h=malloc(4L*N*M),*k=malloc(4L*N*M);FILE*f=fopen(v[1],"rb");if(!fread(h,4,(long)N*M,f)||!fread(k,4,(long)N*M,f))return 1;fclose(f);
 for(int d=0;d<dr;d++){float x=rn()*(N-3)+1,y=rn()*(M-3)+1,dx=0,dy=0,sp=1,wa=1,se=0;if(k[(long)((int)y)*N+(int)x]<=0)continue;for(int q=0;q<90;q++){int a=x,b=y;float u=x-a,w=y-b,e=k[(long)b*N+a];float h0=A(a,b),h1=A(a+1,b),h2=A(a,b+1),h3=A(a+1,b+1);float gx=(h1-h0)*(1-w)+(h3-h2)*w,gy=(h2-h0)*(1-u)+(h3-h1)*u,ho=(h0*(1-u)+h1*u)*(1-w)+(h2*(1-u)+h3*u)*w;dx=dx*.08f-gx*.92f;dy=dy*.08f-gy*.92f;float l=sqrtf(dx*dx+dy*dy);if(l<1e-9)break;dx/=l;dy/=l;float nx=x+dx,ny=y+dy;if(nx<1||ny<1||nx>=N-2||ny>=M-2)break;int a2=nx,b2=ny;float u2=nx-a2,w2=ny-b2;float hn=(A(a2,b2)*(1-u2)+A(a2+1,b2)*u2)*(1-w2)+(A(a2,b2+1)*(1-u2)+A(a2+1,b2+1)*u2)*w2,dh=hn-ho;float cap=fmaxf(-dh,.00003f)*sp*wa*7;if(se>cap||dh>0){float de=(dh>0?fminf(dh,se):(se-cap)*.3f)*e;se-=de;A(a,b)+=de*(1-u)*(1-w);A(a+1,b)+=de*u*(1-w);A(a,b+1)+=de*(1-u)*w;A(a+1,b+1)+=de*u*w;}else{float er=fminf((cap-se)*.10f,-dh)*e;se+=er;A(a,b)-=er*(1-u)*(1-w);A(a+1,b)-=er*u*(1-w);A(a,b+1)-=er*(1-u)*w;A(a+1,b+1)-=er*u*w;}sp=sqrtf(fmaxf(0,sp*sp-dh*60));wa*=.98f;x=nx;y=ny;}}
 f=fopen(v[1],"wb");fwrite(h,4,(long)N*M,f);fclose(f);return 0;}
