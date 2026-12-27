// Looks at a sculpted height map from the ground, with sun shadows. v <in.raw> <out.raw> N M cell drops W H F cam horizon lx ly lz seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned S;static float rn(){S=S*1664525u+1013904223u;return (S>>8)/16777216.f;}
int main(int c,char**v){int N=atoi(v[3]),M=atoi(v[4]);float ce=atof(v[5]);int dr=atoi(v[6]),W=atoi(v[7]),H=atoi(v[8]);float F=atof(v[9]),cam=atof(v[10]),hz=atof(v[11]),lx=atof(v[12]),ly=atof(v[13]),lz=atof(v[14]);S=atoi(v[15]);
 float*h=malloc(4L*N*M),*sh=malloc(4L*N*M),*k=malloc(4L*N*M);FILE*f=fopen(v[1],"rb");fread(h,4,(long)N*M,f);fread(k,4,(long)N*M,f);fclose(f);
#define A(i,j) h[(long)(j)*N+(i)]
 for(int d=0;d<dr;d++){float x=rn()*(N-3)+1,y=rn()*(M-3)+1,dx=0,dy=0,sp=1,wa=1,se=0;if(k[(long)((int)y)*N+(int)x]<=0)continue;for(int q=0;q<90;q++){int a=x,b=y;float u=x-a,w=y-b,e=k[(long)b*N+a];float h0=A(a,b),h1=A(a+1,b),h2=A(a,b+1),h3=A(a+1,b+1);float gx=(h1-h0)*(1-w)+(h3-h2)*w,gy=(h2-h0)*(1-u)+(h3-h1)*u,ho=(h0*(1-u)+h1*u)*(1-w)+(h2*(1-u)+h3*u)*w;dx=dx*.08f-gx*.92f;dy=dy*.08f-gy*.92f;float l=sqrtf(dx*dx+dy*dy);if(l<1e-9)break;dx/=l;dy/=l;float nx=x+dx,ny=y+dy;if(nx<1||ny<1||nx>=N-2||ny>=M-2)break;int a2=nx,b2=ny;float u2=nx-a2,w2=ny-b2;float hn=(A(a2,b2)*(1-u2)+A(a2+1,b2)*u2)*(1-w2)+(A(a2,b2+1)*(1-u2)+A(a2+1,b2+1)*u2)*w2,dh=hn-ho;float cap=fmaxf(-dh,.00003f)*sp*wa*7;if(se>cap||dh>0){float de=(dh>0?fminf(dh,se):(se-cap)*.3f)*e;se-=de;A(a,b)+=de*(1-u)*(1-w);A(a+1,b)+=de*u*(1-w);A(a,b+1)+=de*(1-u)*w;A(a+1,b+1)+=de*u*w;}else{float er=fminf((cap-se)*.10f,-dh)*e;se+=er;A(a,b)-=er*(1-u)*(1-w);A(a+1,b)-=er*u*(1-w);A(a,b+1)-=er*(1-u)*w;A(a+1,b+1)-=er*u*w;}sp=sqrtf(fmaxf(0,sp*sp-dh*60));wa*=.98f;x=nx;y=ny;}}
 float ln=sqrtf(lx*lx+lz*lz),sx=lx/ln,sz=lz/ln,sl=ly/ln; // sun: march each cell toward the light
 for(int j=0;j<M;j++)for(int i=0;i<N;i++){float o=0,h0=A(i,j)+.0012f;for(float t=1.5f;t<900;t+=1+t*.02f){int a=i+sx*t,b=j+sz*t;if(a<0||b<0||a>=N||b>=M)break;float e=(A(a,b)-(h0+t*ce*sl))/(t*ce)*22;if(e>o){o=e;if(o>=1){o=1;break;}}if(h0+t*ce*sl>2)break;}sh[(long)j*N+i]=1-o;}
 float*o=calloc((long)W*H*9,4);float zm=(M-8)*ce;for(int x0=0;x0<W;x0++){float top=H;for(float z=.012f;z<zm;z+=ce*.42f*(1+z*.6f)){float D=1+z,x=(x0-W/2.f)/F*D;float a=x/ce+N/2,b=z/ce;if(a<6||a>=N-7||b<6)continue;int i=a,j=b;float u=a-i,w=b-j;
#define L(P,Q) ((A(P,Q)*(1-u)+A((P)+1,Q)*u)*(1-w)+(A(P,(Q)+1)*(1-u)+A((P)+1,(Q)+1)*u)*w)
  float hh=L(i,j),sy=hz-(hh-cam)/D*F;if(sy<top){float nx=.6f*(L(i-4,j)-L(i+4,j))/(8*ce)+.4f*(L(i-1,j)-L(i+1,j))/(2*ce),nz=.6f*(L(i,j-4)-L(i,j+4))/(8*ce)+.4f*(L(i,j-1)-L(i,j+1))/(2*ce),cu=(L(i-3,j)+L(i+3,j)+L(i,j-3)+L(i,j+3)-4*hh)/(3*ce);int y0=sy<0?0:(int)ceilf(sy),y1=(int)ceilf(top)-1;if(y1>H-1)y1=H-1;for(int y=y0;y<=y1;y++){float*p=o+((long)y*W+x0)*9;p[0]=1;p[1]=hh;p[2]=z;p[3]=nx;p[4]=nz;p[5]=cu;p[6]=sh[(long)j*N+i];p[7]=x;p[8]=cam+(hz-y)*D/F;}top=sy;}}}
 f=fopen(v[2],"wb");fwrite(o,4,(long)W*H*9,f);fclose(f);return 0;}
