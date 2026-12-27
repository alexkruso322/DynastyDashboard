// Sculpts a range from a list of peaks, wears gullies into it with running water, then looks at it from the ground.
// t <peaks.txt> <out.raw> <seed> <droplets> <ridge> <W> <H> <f> <cam> <horizon> <far>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 2400
#define M 660
#define EX 1.42f
static float h[M][N];
static unsigned S; static float rn(){S=S*1664525u+1013904223u;return (S>>8)/16777216.f;}
static float hs(int x,int y){unsigned n=x*374761393u+y*668265263u+S*0u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777216.f;}
static float vn(float x,float y){int a=floorf(x),b=floorf(y);float u=x-a,v=y-b;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10);return (hs(a,b)*(1-u)+hs(a+1,b)*u)*(1-v)+(hs(a,b+1)*(1-u)+hs(a+1,b+1)*u)*v;}
static float ridge(float x,float y,int o){float s=0,a=.5,w=1;for(int i=0;i<o;i++){float n=1-fabsf(2*vn(x,y)-1);n*=n;s+=n*a*w;w=fminf(1,fmaxf(0,n*1.6f));x=x*2.03f+17.3f;y=y*2.03f+9.1f;a*=.5;}return s;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");float P[64][5];int np=0;while(np<64&&fscanf(f,"%f %f %f %f %f",P[np],P[np]+1,P[np]+2,P[np]+3,P[np]+4)==5)np++;fclose(f);
 int seed=atoi(v[3]),drops=atoi(v[4]);float rg=atof(v[5]);int W=atoi(v[6]),H=atoi(v[7]);float F=atof(v[8]),cam=atof(v[9]),hz=atof(v[10]),farz=atof(v[11]);S=seed;
 // world: x -1.8..1.8, z 0..2 ; cell .002
 for(int j=0;j<M;j++)for(int i=0;i<N;i++){float x=(i-N/2)*.003f,z=j*.003f;float wx=x+.10f*(vn(x*5+seed,z*5)-.5f)+.03f*(vn(x*17,z*17+seed)-.5f),wz=z+.10f*(vn(x*5+40,z*5+seed)-.5f)+.03f*(vn(x*17+9,z*17)-.5f);float b=0;for(int k=0;k<np;k++){float dx=(wx-P[k][0])/P[k][3],dz=(wz-P[k][1])/P[k][4],an=atan2f(dz,dx),d=sqrtf(dx*dx+dz*dz);float wb=1.6f*(vn(x*6+k*7,z*6)-.5f)+.7f*(vn(x*14+k,z*14)-.5f);d*=.80f+.62f*fabsf(sinf(an*1.5f+k*1.7f+wb*fminf(1,d*2)))+.26f*fabsf(sinf(an*4.f+k+wb*1.6f*fminf(1,d*2)))*fminf(1,d*3);float q=d<1?powf(1-d,EX):0;q*=P[k][2];b=b>q?b+(q*q*.06f):q+b*b*.06f;}
  float r=ridge(x*2.6f+seed,z*2.6f+3,5);h[j][i]=b*(1-rg*.5f+rg*r)+.010f*r;}
 // water
 for(int d=0;d<drops;d++){float x=rn()*(N-3)+1,y=rn()*(M-3)+1,dx=0,dy=0,sp=1,wa=1,se=0;for(int k=0;k<70;k++){int a=x,b=y;float u=x-a,w=y-b;float h0=h[b][a],h1=h[b][a+1],h2=h[b+1][a],h3=h[b+1][a+1];float gx=(h1-h0)*(1-w)+(h3-h2)*w,gy=(h2-h0)*(1-u)+(h3-h1)*u,ho=(h0*(1-u)+h1*u)*(1-w)+(h2*(1-u)+h3*u)*w;dx=dx*.08f-gx*.92f;dy=dy*.08f-gy*.92f;float l=sqrtf(dx*dx+dy*dy);if(l<1e-9)break;dx/=l;dy/=l;float nx=x+dx,ny=y+dy;if(nx<1||ny<1||nx>=N-2||ny>=M-2)break;int a2=nx,b2=ny;float u2=nx-a2,w2=ny-b2;float hn=(h[b2][a2]*(1-u2)+h[b2][a2+1]*u2)*(1-w2)+(h[b2+1][a2]*(1-u2)+h[b2+1][a2+1]*u2)*w2,dh=hn-ho;float cap=fmaxf(-dh,.00003f)*sp*wa*7;if(se>cap||dh>0){float de=dh>0?fminf(dh,se):(se-cap)*.3f;se-=de;h[b][a]+=de*(1-u)*(1-w);h[b][a+1]+=de*u*(1-w);h[b+1][a]+=de*(1-u)*w;h[b+1][a+1]+=de*u*w;}else{float er=fminf((cap-se)*.10f,-dh);se+=er;h[b][a]-=er*(1-u)*(1-w);h[b][a+1]-=er*u*(1-w);h[b+1][a]-=er*(1-u)*w;h[b+1][a+1]-=er*u*w;}sp=sqrtf(fmaxf(0,sp*sp-dh*60));wa*=.98f;x=nx;y=ny;}}
 static float g[M][N];for(int q=0;q<2;q++){for(int j=1;j<M-1;j++)for(int i=1;i<N-1;i++)g[j][i]=(h[j][i]*4+h[j][i-1]+h[j][i+1]+h[j-1][i]+h[j+1][i])/8;memcpy(h,g,sizeof h);}
 float*o=calloc(W*H*6,4);for(int sx=0;sx<W;sx++){float top=H;for(float z=.02f;z<farz;z+=.0009f*(1+z)){float D=1+z,x=(sx-W/2.f)/F*D;float a=x/.003f+N/2,b=z/.003f;if(a<6||a>=N-7||b>=M-7||b<6)continue;int i=a,j=b;float u=a-i,w=b-j;
#define L(A,B) ((h[(B)][(A)]*(1-u)+h[(B)][(A)+1]*u)*(1-w)+(h[(B)+1][(A)]*(1-u)+h[(B)+1][(A)+1]*u)*w)
  float hh=L(i,j),sy=hz-(hh-cam)/D*F;if(sy<top){float nx=.72f*(L(i-5,j)-L(i+5,j))/.030f+.28f*(L(i-1,j)-L(i+1,j))/.006f,nz=.72f*(L(i,j-5)-L(i,j+5))/.030f+.28f*(L(i,j-1)-L(i,j+1))/.006f,cu=(L(i-2,j)+L(i+2,j)+L(i,j-2>0?j-2:0)+L(i,j+2)-4*hh)/.002f;int y0=sy<0?0:(int)ceilf(sy),y1=(int)ceilf(top)-1;if(y1>H-1)y1=H-1;for(int y=y0;y<=y1;y++){float*p=o+(y*W+sx)*6;p[0]=1;p[1]=hh;p[2]=z;p[3]=nx;p[4]=nz;p[5]=cu;}top=sy;}}}
 f=fopen(v[2],"wb");fwrite(o,4,W*H*6,f);fclose(f);return 0;}
