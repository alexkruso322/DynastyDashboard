# Draws the little matchup players as fine pixel art in the manner of 16-bit football games and writes them out as shapes the page can color. Original figures.
# usage: python3 men.py <out.json> [preview.png]
import numpy as np, sys, json, math
R=1.5; W,H,OX,OY=84,81,39,75   # grid, and the cell that sits at the feet; drawn R cells to a unit
yy,xx=np.mgrid[0:H,0:W]; PX=(xx-OX+.5)/R; PY=(yy-OY+.5)/R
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
OUT=dict([(c,'j') for c in 'JDId']+[(c,'p') for c in 'PQtqSVNAaR']+[(c,'k') for c in 'KL']+[(c,'e') for c in 'EFUTMf']+[('X','O'),('O','O')])
class G:
    def __init__(s): s.g=np.full((H,W),'.',dtype='<U1')
    def set(s,m,c): s.g[m]=c
    def px(s,c,*q):
        for x,y in q: s.g[OY+y,OX+x]=c
    def over(s,m,c): s.g[grow(m)&~m&(s.g!='.')]=c   # a thin shadow where one part passes in front of another
    def done(s):  # a soft edge: each part is rimmed with a deep shade of its own color
        g=s.g; e=g.copy()
        for y in range(1,H-1):
            for x in range(1,W-1):
                if g[y,x]=='.':
                    for c in (g[y-1,x],g[y,x-1],g[y,x+1],g[y+1,x]):
                        if c!='.': e[y,x]=OUT.get(c,'j'); break
        return e
# J D I d jersey, shade, light, deep · P Q R pants, shade, deep · E F U helmet · T trim · M mask · K L skin · S V sock · X shoe · A a glove · letters past 0x100 number cells · j p k e O rims
def helmet(g,x,y,deg=0):  # a round shell with a cage on the front, turned as one piece about its middle
    a=math.radians(deg); U=(PX-x)*math.cos(a)+(PY-y)*math.sin(a); V=-(PX-x)*math.sin(a)+(PY-y)*math.cos(a); rr=np.hypot(U,V)
    shell=(np.hypot(U/4.55,V/4.3)<=1)&~((U>1.3)&(V>-.5))|((U>-3.9)&(U<1.5)&(V>0)&(V<3.7)&(np.hypot((U+1)/3.4,(V-.4)/3.6)<=1))
    face=(U>=1.2)&(U<3.9)&(V>-.6)&(V<3.5)&(np.hypot(U/4.3,V/4.2)<=1.02)
    bar=lambda u0,u1,v,w=.36:(U>u0)&(U<u1)&(abs(V-v)<w)
    cage=bar(1.0,4.9,.75)|bar(1.2,4.7,2.05)|bar(.4,4.2,3.35,.4)|((abs(U-4.75+.16*(V-.6)**2*.6)<.4)&(V>.4)&(V<3.6))
    m=shell|face|cage; g.over(m,'O'); g.set(face,'L'); g.set(face&(V<.5)&(U>2),'K'); g.set(face&(V>2.4),'O'); g.set(face&(abs(U-3)<.36)&(abs(V-.05)<.36),'O')
    g.set(shell,'E'); g.set(shell&((V>1.7)|(U<-3)|(rr>3.75)&(U<-1)&(V>-1.6)),'U'); g.set(shell&(np.hypot((U-1)/1.9,(V+2.2)/.95)<=1),'F'); 
    g.set(shell&(rr>3.35)&(V<-1.2)&(U>-3.4),'T'); g.set(shell&(U>.6)&(U<4.6)&(V>-1.1)&(V<-.45),'U'); g.set(np.hypot(U+.5,V-1)<.62,'O'); g.set(cage,'M')
def shoe(g,ax,ay,deg=0):  # heel under the ankle, toe forward, a pale sole
    a=math.radians(deg); U=(PX-ax)*math.cos(a)+(PY-ay)*math.sin(a); V=-(PX-ax)*math.sin(a)+(PY-ay)*math.cos(a)
    up_=(U>-1.75)&(U<1.45)&(V>-.5)&(V<2.2)|(np.hypot((U-1.5)/2.35,(V-1.95)/1.25)<=1)&(V<2.2)|(np.hypot((U+.6)/1.3,(V-1.3)/1.3)<=1)
    sole=(U>-1.8)&(U<3.75)&(V>=1.7)&(V<2.45); g.set(up_,'X'); g.set(sole,'a'); g.set(up_&(U>.7)&(U<1.6)&(V>.35)&(V<.95),'a')
def leg(g,hip,knee,an,far=0,deg=0,st=1):
    P,Q,R_=('Q','Q','R') if far else ('P','Q','R'); th=seg(hip,knee,3.6,2.35); mid=(knee[0]*.62+an[0]*.38-.35,knee[1]*.62+an[1]*.38); sh=seg(knee,mid,2.1,1.95)|seg(mid,an,1.95,1.15); m=th|sh
    shoe(g,an[0],an[1],deg)
    if not far: g.over(m,'R')
    g.set(m,P); g.set(m&~(lf(m)&lf(lf(m))),Q); g.set(m&~(rt(m)&rt(rt(m))),'Q' if not far else 'R'); g.set(m&~dn(m),R_)
    dx,dy=an[0]-knee[0],an[1]-knee[1]; n=math.hypot(dx,dy); t=((PX-knee[0])*dx+(PY-knee[1])*dy)/n/n; s=sh&(t>.5); g.set(s,'V' if far else 'S'); 
    if not far: g.set(s&~(rt(s)&rt(rt(s))),'V')
    g.set(sh&(t>.5)&(t<.6),'a' if far else 'A')
    if not far and st:  # a clean stripe down the outside of the thigh
        g.set(seg((hip[0]-.5,hip[1]+1.6),(knee[0]-.5,knee[1]-.6),.62)&th,'T')
def arm(g,sh,el,hd,far=0,cut=.55):
    K,L=('L','L') if far else ('K','L'); a=seg(sh,el,2.5,1.75); f=seg(el,hd,1.7,1.25); h=disc(hd[0],hd[1],1.55); m=a|f|h
    if not far: e=grow(m)&~m; w=np.isin(g.g,list('PQRAaSVX')); g.set(e&(g.g!='.')&~w,'d'); g.set(e&w,'R')
    g.set(f,K); g.set(a,K); g.set((f|a)&~lf(f|a),L); dx,dy=el[0]-sh[0],el[1]-sh[1]; n=math.hypot(dx,dy); u=((PX-sh[0])*dx+(PY-sh[1])*dy)/n; sl=a&(u<n*cut); g.set(sl,'D' if far else 'J'); 
    if not far: g.set(sl&~lf(sl),'D'); g.set(sl&~up(sl),'I')
    g.set(a&(u>=n*cut)&(u<n*cut+1.1),'T' if not far else 'a'); g.set(h,'a' if far else 'A')
def trunk(g,hip,sh,r0,r1,num=None):  # jersey from belt to shoulders: lit on top, deep fold underneath
    m=seg(hip,sh,r0,r1); g.over(m,'q'); g.set(m,'J'); under=m&(~dn(m)|~dn(dn(m))&(PX<(hip[0]+sh[0])/2+2)); g.set(under,'D'); g.set(m&~dn(m),'d'); g.set(m&~up(m),'I')
    c=disc(sh[0]+.6,sh[1]-.3,r1*.62,r1*.66); g.set(c&m,'I'); g.set(c&m&(PY>sh[1]+1.2),'J')
    dx,dy=sh[0]-hip[0],sh[1]-hip[1]; n=math.hypot(dx,dy); u=((PX-hip[0])*dx+(PY-hip[1])*dy)/n; b=m&(u<-r0+1.6); g.set(b,'q')
    a=np.hypot(PX-sh[0]-.4,PY-sh[1]+.2); g.set(m&(a>r1*.70)&(a<r1*.70+.8)&(PX<sh[0]+.6)&(PY<sh[1]+(4 if num is None else -1.2)),'T')   # shoulder stripe
    for k,w in ((.30,.34),(.52,.3)):  # folds in the jersey where it gathers at the waist
        x,y=hip[0]+dx*k,hip[1]+dy*k; g.set(m&seg((x+.8,y+r0*.86),(x-.9,y+.4),w),'D')
def seat(g,x,y,r): m=disc(x,y,r,r); g.set(m,'P'); g.set(m&~rt(m),'Q')
F={}
# set and waiting: bent at the waist, elbows back, hands on the knees, eyes down the line
g=G(); arm(g,(8,-27.6),(4.2,-20.6),(8.6,-14.4),1); leg(g,(-5.6,-20.4),(5,-12.8),(3.2,-4),1); leg(g,(-8.2,-20.4),(.4,-11.8),(-2.6,-2.4)); seat(g,-8,-21.4,4)
trunk(g,(-6.6,-23.6),(4.6,-30.2),4.1,5); helmet(g,11.2,-34.6,20); arm(g,(5.8,-28.4),(-.4,-20.6),(4.4,-13.4)); F['s']=g.done()
# quarterback in the gun: taller, hands out for the snap
g=G(); arm(g,(5,-29),(8.4,-23.6),(12.6,-25.4),1); leg(g,(.4,-20.4),(4.2,-11.8),(3.6,-4),1); leg(g,(-2.2,-20.4),(-.6,-11.4),(-2.8,-2.4)); seat(g,-1.8,-21.4,3.9)
trunk(g,(-1,-23.4),(3,-30.6),4.3,5.2); helmet(g,7.2,-37,6); arm(g,(6.2,-29),(6.6,-22.8),(12,-24)); F['q']=g.done()
# lineman: hips up, shoulders over one hand, both feet planted under him
g=G(); arm(g,(8.4,-19),(3.4,-14.4),(5.2,-10.2),1); leg(g,(-6.2,-17.6),(1,-10.8),(-.8,-4),1); leg(g,(-8.8,-17.6),(-3.6,-9.8),(-6.6,-2.4)); seat(g,-8.6,-18.8,4.6)
trunk(g,(-4.4,-20.6),(4.6,-23.4),4.2,5.7); helmet(g,12.4,-24.6,22); arm(g,(6.2,-20.6),(8.4,-10.8),(11.2,-1.6),0,.46); F['l']=g.done()
# the run: long strides, forward lean, arms pumping
def run(k):
    g=G(); y=(-.6,.6,-.6,.6)[k]
    A=[((7.2,-14.6),(11.8,-6),(-5,-12.2),(-12.4,-8),-12,62),((4.4,-12),(3.4,-2.6),(1.8,-12),(-6.4,-9.4),0,72),((-5,-12.2),(-12.4,-8),(7.2,-14.6),(11.8,-6),62,-12),((1.8,-12),(-6.4,-9.4),(4.4,-12),(3.4,-2.6),72,0)][k]
    fk,ff,nk,nf,fa,na=A; q=(1,.45,-1,-.45)[k]
    arm(g,(6,-28.6+y),(5-5*q,-22+y),(8.4-6*q,-19.6-1.6*q+y),1); leg(g,(.4,-20.4+y),fk,ff,1,fa); leg(g,(-1.4,-20.4+y),nk,nf,0,na); seat(g,-1.4,-21.2+y,3.9)
    trunk(g,(-.6,-23.2+y),(4.6,-30.2+y),4,4.9,0); helmet(g,9.6,-36+y,10); arm(g,(2.6,-29.4+y),(1.4+5*q,-22.4+y),(5.4+6.4*q,-20.6-3*q+y)); return g.done()
for k in range(4): F['r%d'%k]=run(k)
# touchdown: both arms up
g=G(); arm(g,(5,-29.6),(9.2,-35),(9,-42.6),1); leg(g,(1.4,-20.4),(3.8,-11.8),(3.6,-3.4),1); leg(g,(-1.8,-20.4),(-2.8,-11.4),(-4,-2.4)); seat(g,-.8,-21.2,4)
trunk(g,(0,-23.2),(.6,-30.4),4.4,5.4,0); helmet(g,2.4,-37,-8); arm(g,(-3.4,-29.8),(-8,-35.4),(-8.2,-43)); F['w']=g.done()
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
    mixd=lambda h:'#%02x%02x%02x'%tuple(int(int(h[i:i+2],16)*.42) for i in(1,3,5))
    PAL=lambda c,cd,cl,h,hd,hl,s:dict(O='#0a1020',J=c,D=cd,I=cl,d=cd,q='#3a4356',P='#f4f6fa',Q='#c3ccd9',E=h,F=hl,U=hd,T=s,t=c,M='#cfd6e0',K='#a8704a',L='#7d4f33',S=c,V=cd,X='#141a28',A='#ffffff',a='#b9c2d0',R='#8a94a6',j=mixd(c),p='#5b6475',k='#4d2f1c',e=mixd(h))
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
    cv2.imwrite(sys.argv[2],cv2.resize(np.vstack(rows),None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST))
