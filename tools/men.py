# Draws the little matchup players as fine pixel art and writes them out as shapes the page can color. Original figures.
# usage: python3 men.py <out.json> [preview.png]
import numpy as np, sys, json, math
W,H,OX,OY=44,46,20,42   # grid, and the cell that sits at the feet
yy,xx=np.mgrid[0:H,0:W]; PX=xx-OX+.5; PY=yy-OY+.5
def seg(a,b,r0,r1=None):
    r1=r0 if r1 is None else r1; ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay; t=np.clip(((PX-ax)*dx+(PY-ay)*dy)/(dx*dx+dy*dy+1e-9),0,1); return np.hypot(PX-ax-t*dx,PY-ay-t*dy)<=r0+(r1-r0)*t
def poly(p):
    m=np.zeros((H,W),bool); n=len(p)
    for i in range(n):
        (x0,y0),(x1,y1)=p[i],p[(i+1)%n]
        with np.errstate(divide='ignore',invalid='ignore'): m^=((y0>PY)!=(y1>PY))&(PX<(x1-x0)*(PY-y0)/(y1-y0+1e-12)+x0)
    return m
disc=lambda x,y,r,ry=None:((PX-x)/r)**2+((PY-y)/(ry or r))**2<=1
box=lambda x0,y0,x1,y1:(PX>x0)&(PX<x1)&(PY>y0)&(PY<y1)
up=lambda m:np.vstack([np.zeros((1,W),bool),m[:-1]]); dn=lambda m:np.vstack([m[1:],np.zeros((1,W),bool)]); lf=lambda m:np.hstack([np.zeros((H,1),bool),m[:,:-1]]); rt=lambda m:np.hstack([m[:,1:],np.zeros((H,1),bool)])
grow=lambda m:m|up(m)|dn(m)|lf(m)|rt(m)
class G:
    def __init__(s): s.g=np.full((H,W),'.',dtype='<U1')
    def part(s,m,base,hi=None,lo=None,sep=None):  # one piece: base tone, light along its top and front, shade underneath
        if sep: e=grow(m)&~m&(s.g!='.'); s.g[e]=sep
        s.g[m]=base
        if lo: s.g[m&~dn(m)]=lo; s.g[m&~lf(m)&~np.roll(m,0,0)|(m&~lf(m)&(base!='K'))]=lo
        if hi: s.g[m&~up(m)]=hi
    def set(s,m,c): s.g[m]=c
    def px(s,c,*q): 
        for x,y in q: s.g[OY+y,OX+x]=c
    def done(s): m=s.g!='.'; s.g[grow(m)&~m]='O'; return s.g
# J D I jersey, its shade and light · P Q pants · E F U helmet, light, shade · T helmet stripe · M mask · K L skin · S V sock · X shoe · N number · A glove
def helmet(g,x,y):
    m=disc(x,y,4.9,4.7)&(PY<y+3.6)|box(x-4.6,y-.5,x-.4,y+4.1); g.part(m,'E',None,None,sep='O'); g.set(m&(PX<x-2.6)&(PY>y-1.2),'U'); g.set(m&(PY>y+2.2)&(PX<x+.6),'U'); g.set(m&disc(x-.2,y-2.6,3.1,1.2),'F'); top=m&~up(m); g.set(top,'T'); g.set(m&up(top)&(np.abs(PX-x+.4)<2.6),'T')
    f=box(x+1.6,y-.6,x+4.1,y+4)&~(PY<y-.6); g.set(f,'K'); g.set(f&(PY>y+2.8),'L'); g.px('O',(int(x+2),int(y)) )
    X,Y=int(x),int(y); g.px('O',(X-1,Y+1)); g.px('M',*[(X+k,Y+1) for k in(3,4,5)],(X+5,Y+2),*[(X+k,Y+3) for k in(2,3,4,5)],(X+1,Y+2)); g.px('E',(X+4,Y-1),(X+3,Y-1))
def leg(g,hip,knee,foot,far=0,toe=1):
    P,Q=('Q','Q') if far else ('P','Q'); g.part(seg(hip,knee,2.75,2.15),P,None,None,sep='q' if not far else None); m=seg(hip,knee,2.75,2.15); g.set(m&~rt(m)&(PY<knee[1]+.5) if 0 else m&(~lf(m)),'Q')
    if not far: g.set(seg((hip[0]-.4,hip[1]+1),(knee[0]-.5,knee[1]-1),.62),'t')
    an=(foot[0]-.6,foot[1]-2); s=seg(knee,an,1.95,1.5)&(PY>knee[1]+.6 if knee[1]<foot[1]-3 else True)&~seg(hip,knee,2.2,1.7); g.set(s,'V' if far else 'S'); 
    if not far: g.set(s&(np.hypot(PX-an[0],PY-an[1])<2.4)&(np.hypot(PX-an[0],PY-an[1])>1.3),'N')
    if toe==1: b=box(foot[0]-2.6,foot[1]-2,foot[0]+2.6,foot[1])&~box(foot[0]+1.4,foot[1]-2,foot[0]+3,foot[1]-1)
    else: b=seg((foot[0]-1.4,foot[1]-1.8),(foot[0]-2.4,foot[1]+.6),1.15)
    g.set(b,'X')
def arm(g,sh,el,hd,far=0):
    a,b=('L','L') if far else ('K','L'); m=seg(sh,el,2.05,1.85); f=seg(el,hd,1.75,1.45); 
    if not far: e=grow(m|f)&~(m|f)&(g.g!='.'); g.set(e,'d')
    g.set(f,a); g.set(f&~dn(f),b); g.set(m,'D' if far else 'J'); 
    if not far: g.set(m&~up(m),'I'); dx,dy=el[0]-sh[0],el[1]-sh[1]; n=math.hypot(dx,dy); u=((PX-sh[0])*dx+(PY-sh[1])*dy)/n; g.set(m&(u>n*.52),a); g.set(m&(u>n*.52)&(u<n*.52+1.15),'T')
    h=disc(hd[0],hd[1],1.6); g.set(h,'a' if far else 'A')
def torso(g,p,num=None):
    m=poly(p); g.part(m,'J',None,None,sep='q'); g.set(m&~dn(m),'D'); g.set(m&~lf(m)|(m&~lf(lf(m))),'D'); g.set(m&~up(m),'I'); g.set(m&up(~up(m)&m)&(PX>-2),'I')
    if num:
        for k in range(35): g.px(chr(0x100+k),(num[0]+k%7,num[1]+k//7))
def pads(g,p): m=poly(p); g.part(m,'J',None,None,sep='D'); g.set(m&~up(m),'I'); g.set(m&up(m&~up(m))&(np.abs(PX-1)<4),'I'); g.set(m&~dn(m),'D')
F={}
# a skill player set and ready: knees bent, weight forward, hands loose
def stand(lean=0,arms='set'):
    g=G(); L=lean
    if arms=='set': arm(g,(3.2+L,-18),(6+L,-14.6),(8.6+L,-12.4),1)
    if arms=='qb': arm(g,(3+L,-17.4),(6+L,-14.2),(9.4+L,-14.4),1)
    leg(g,(1.2,-10.3),(5.6,-6.2),(4.4,0),1); leg(g,(-2.2,-10.3),(.6,-5.8),(-4,0),0)
    g.set(poly([(-5,-12.4),(4.4,-12.4),(4.6,-9),(1,-8),(-4.8,-8.6)]),'P'); g.set(box(-5,-12.4,4.6,-11.4),'T')
    torso(g,[(-5.6+L,-20),(5.6+L,-20.2),(5.4+L,-16),(4.4,-12),(-4.8,-12)],(int(-3+L),-17))
    pads(g,[(-7+L,-17.4),(-6.6+L,-19.8),(-3.6+L,-21.8),(4+L,-21.8),(6.8+L,-19.6),(6.8+L,-17.6),(2+L,-18.4),(-3+L,-18.2)])
    if arms=='set': arm(g,(-3.4+L,-18.6),(-3.6+L,-13.6),(1.4+L,-10.8))
    if arms=='qb': arm(g,(-2.6+L,-18.2),(1+L,-13.4),(6+L,-13.4))
    helmet(g,2.2+L,-25.2); return g.done()
F['s']=stand(2.4); F['q']=stand(0,'qb')
# a lineman down in his stance: wide back, hips high, one hand in the grass
g=G(); arm(g,(5.6,-11.4),(8.8,-7),(10.6,-2.4),1)
leg(g,(-7,-10.5),(-1.2,-6.8),(-3,0),1); leg(g,(-9.4,-10.5),(-6,-5.6),(-10.6,0),0)
m=disc(-9.2,-11,4.9,4.6)|poly([(-9,-15.4),(-3,-15.4),(-3,-8),(-8,-7)]); g.part(m,'P',None,None); g.set(m&(PX<-11.6),'Q'); g.set(m&~dn(m)&(PX>-8),'Q'); g.set(seg((-10.6,-9.6),(-7.4,-6.6),.7),'t'); g.set(seg((-4.6,-15.8),(-3.4,-8),.85),'T')
torso(g,[(-4.6,-16.2),(1,-18.4),(7.6,-18.2),(9,-12.6),(5,-8.4),(-3.6,-7.8)],(-3,-14))
pads(g,[(1.4,-18),(4.6,-19.8),(9,-19),(10.8,-15.6),(9.6,-13),(4.6,-14.2)])
arm(g,(6,-14.6),(6.6,-8.4),(7.6,-1.8)); helmet(g,12,-17.6); F['l']=g.done()
# four steps of a run
def run(k):
    g=G(); y=(-1.2,0,-1.2,0)[k]; A=[((6.8,-7.6),(9.6,-1.6),(-3.6,-7.2),(-10,-3.4)),((3.4,-6.4),(1.6,0),(.6,-6.4),(-5.6,-4.2)),((-3.6,-7.2),(-10,-3.4),(6.8,-7.6),(9.6,-1.6)),((.6,-6.4),(-5.6,-4.2),(3.4,-6.4),(1.6,0))][k]
    fk,ff,nk,nf=A; s=1 if k<2 else -1; q=(1,.35)[k%2]*s
    arm(g,(3.4,-18+y),(3.4-4.4*q,-14.2+y),(5.6-3.4*q,-12.6+y),1); leg(g,(.8,-10.6+y),fk,ff,1,1 if ff[0]>-3 else 0); leg(g,(-.8,-10.6+y),nk,nf,0,1 if nf[0]>-3 else 0)
    g.set(poly([(-4.6,-12.6+y),(4.4,-12.6+y),(4.2,-9+y),(0,-8+y),(-4.4,-8.8+y)]),'P'); g.set(box(-4.6,-12.6+y,4.6,-11.6+y),'T')
    torso(g,[(-3.6,-20.4+y),(7,-20.6+y),(6.4,-16+y),(4.4,-12+y),(-4.6,-12+y)],(-1,-17)); pads(g,[(-5,-17.6+y),(-4.6,-20+y),(-1.8,-22+y),(5.6,-22+y),(8.4,-19.8+y),(8.2,-17.8+y),(4,-18.6+y),(-1,-18.4+y)])
    arm(g,(-1.6,-18.8+y),(-1.2+4*q-1.4,-14+y),(1.6+4.6*q,-12.8+y-(1 if q>0 else 0))); helmet(g,4.2,-25.4+int(round(y))); return g.done()
for k in range(4): F['r%d'%k]=run(k)
# arms up in the end zone
g=G(); arm(g,(3.6,-19),(8,-23.6),(8.8,-30),1); leg(g,(1.6,-10.5),(3.8,-5.8),(4.2,0),1); leg(g,(-1.8,-10.5),(-3,-5.8),(-4,0),0); g.set(poly([(-5,-12.4),(4.4,-12.4),(4.6,-9),(1,-8),(-4.8,-8.6)]),'P'); g.set(box(-5,-12.4,4.6,-11.4),'T')
torso(g,[(-5.4,-20),(5.4,-20.2),(5.2,-16),(4.4,-12),(-4.8,-12)],(-3,-17)); pads(g,[(-6.6,-17.4),(-6.6,-20),(-3.6,-21.8),(4,-21.8),(6.6,-20),(6.6,-17.6),(2,-18.4),(-3,-18.2)]); helmet(g,1.4,-25.4); arm(g,(-4.2,-19.4),(-8.2,-23.6),(-8.2,-30)); F['w']=g.done()
def rle(g):
    o='';f=g.ravel();x=0
    while x<len(f):
        e=x
        while e<len(f) and f[e]==f[x]: e+=1
        n=e-x; o+=(str(n) if n>1 else '')+(f[x] if ord(f[x])<256 else chr(0x100+ord(f[x])-0x100)); x=e
    return o
ORD=['s','q','l','r0','r1','r2','r3','w']; D=[rle(F[k]) for k in ORD]; json.dump(D,open(sys.argv[1],'w'),separators=(',',':'),ensure_ascii=True); print(sum(map(len,D)))
if len(sys.argv)>2:
    import cv2
    def hx(s): return [int(s[i:i+2],16) for i in(5,3,1)]
    PAL=lambda c,cd,cl,h,hd,hl,s:dict(O='#0a1020',J=c,D=cd,I=cl,d=cd,q='#3a4356',P='#f4f6fa',Q='#c3ccd9',E=h,F=hl,U=hd,T=s,t=c,M='#cfd6e0',K='#a8704a',L='#7d4f33',S=c,V=cd,X='#141a28',N='#ffffff',A='#ffffff',a='#b9c2d0')
    A=PAL('#0f9d8a','#0a6e61','#45bfae','#132040','#0a1328','#33487c','#ff7a1a'); B=PAL('#2f62d9','#20479f','#6a92ee','#2f62d9','#20479f','#7ea2f5','#ffffff')
    rows=[]
    for P in(A,B):
        r=[]
        for k in F:
            im=np.zeros((H,W,3),np.uint8); im[:]=hx('#5aa64c')
            for c,v in P.items(): im[F[k]==c]=hx(v)
            im[np.vectorize(ord)(F[k])>=256]=hx(P['J'])
            r.append(im if P is A else im[:,::-1])
        rows.append(np.hstack(r))
    cv2.imwrite(sys.argv[2],cv2.resize(np.vstack(rows),None,fx=5,fy=5,interpolation=cv2.INTER_NEAREST))
