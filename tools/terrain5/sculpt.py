# The landscapes behind Great Wall, Yosemite, Lunar Bowl and Swiss Alps: sculpted as height maps, lit, then painted in flat steps of tone. python3 sculpt.py <name...>. Original artwork.
import subprocess,numpy as np,cv2,sys,math,os
import cairocffi as C
os.chdir(os.path.dirname(os.path.abspath(__file__)))
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.float32)
W,H,F=2600,460,1650   # five pixels to a unit; covers 284..804 across and 0..92 down
def noise(shape,s,seed,sy=None):
    r=np.random.default_rng(seed); q=r.random((int(shape[0]/(sy or s))+4,int(shape[1]/s)+4)).astype(np.float32); return cv2.resize(q,(int((q.shape[1])*s),int((q.shape[0])*(sy or s))),interpolation=cv2.INTER_CUBIC)[:shape[0],:shape[1]]
def fbm(shape,s,seed,o=5,ridge=False):
    t=0;a=.5;k=0
    for i in range(o):
        n=noise(shape,max(2,s/2**i),seed+i); n=1-np.abs(2*n-1) if ridge else n; t=t+a*(n*n if ridge else n); k+=a; a*=.5
    return t/k
def grid(N,M,ce): return np.meshgrid((np.arange(N,dtype=np.float32)-N//2)*ce,np.arange(M,dtype=np.float32)*ce)
def run(h,ce,drops,cam,hz,L,seed=3,ero=None):
    M,N=h.shape; e=np.ones_like(h) if ero is None else ero
    with open('in.raw','wb') as f: f.write(h.astype(np.float32).tobytes()); f.write(e.astype(np.float32).tobytes())
    subprocess.run(['./v','in.raw','out.raw',*map(str,(N,M,ce,drops,W,H,F,cam,hz*5,*L,seed))],check=True); a=np.fromfile('out.raw',np.float32).reshape(H,W,9); os.remove('in.raw'); os.remove('out.raw'); return a
def lam(a,L,v=1):
    nx,nz=a[...,3]*v,a[...,4]*v; k=1/np.sqrt(1+nx*nx+nz*nz); L=np.array(L)/np.linalg.norm(L); return np.clip((nx*L[0]+L[1]-nz*L[2])*k,0,1),k
def ramp(t,cols):
    n=len(cols); t=np.clip(t,0,.9999)*n; i=np.floor(t).astype(int); fr=np.clip((t-i-.32)/.36,0,1); q=np.array([hx(c) for c in cols]); j=np.minimum(i+1,n-1); return q[i]+(q[j]-q[i])*fr[...,None]
mixc=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
sm=lambda e0,e1,x:np.clip((x-e0)/(e1-e0),0,1)**2*(3-2*np.clip((x-e0)/(e1-e0),0,1))
class Cv:   # draw on top of a picture
    def __init__(s): s.b=bytearray(W*H*4); s.sf=C.ImageSurface.create_for_data(s.b,C.FORMAT_ARGB32,W,H,W*4); s.c=C.Context(s.sf)
    def over(s,img,al):
        s.sf.flush(); t=np.frombuffer(s.b,np.uint8).reshape(H,W,4).astype(np.float32); A=t[...,3:]/255; na=A+al[...,None]*(1-A); return (t[...,2::-1]+img*al[...,None]*(1-A))/np.maximum(na,1e-3),na[...,0]
def proj(a,x,h,z,cam,hz,tol=.03):   # a point in the world on the picture; None when hidden
    D=1+z; px=W/2+x/D*F; py=hz*5-(h-cam)/D*F
    if not(0<=px<W and 0<=py<H): return None
    q=a[int(py),int(px)]; return (px,py,5*330/D) if q[0]==0 or q[2]>z-tol else None
def trees(img,al,a,pal,hazef,n,size,prob,seed,shape='round',lightx=-1,sh=None):   # crowns painted far to near
    r=np.random.default_rng(seed); X=r.integers(3,W-3,n); Y=r.integers(3,H-2,n); z=a[Y,X,2]; o=np.argsort(-z); g=Cv(); c=g.c; dk,md,lt=[[hx(k) for k in q] for q in pal]
    P=prob[Y,X]; U=r.random(n)
    for i in o:
        if a[Y[i],X[i],0]<=0 or U[i]>P[i]: continue
        x,y=float(X[i]),float(Y[i]); zz=z[i]; s=size/(1+zz)*r.uniform(.7,1.3); hc,hk=hazef(zz,a[Y[i],X[i],1]); lv=1 if sh is None else float(sh[Y[i],X[i]]); q=lambda k:tuple(np.minimum(255,(k*lv+(hc-k*lv)*hk))/255); D,Md,Lt=q(dk[r.integers(len(dk))]),q(md[r.integers(len(md))]),q(lt[r.integers(len(lt))])
        c.save(); c.translate(x,y); c.scale(s,s)
        if shape=='round' or (shape=='mix' and r.random()<.6):
            for dx,dy,rr,k in((.06,-.5,.52,D),(-.05*-lightx,-.62,.45,Md),(.17*lightx,-.76,.24,Lt)): c.arc(dx,dy,rr,0,7); c.set_source_rgb(*k); c.fill()
        else:
            for k in range(3):
                y0=-.1-k*.52; w=.46-.12*k; c.move_to(0,y0-.9); c.line_to(w,y0); c.line_to(-w,y0); c.close_path(); c.set_source_rgb(*D); c.fill(); c.move_to(0,y0-.9); c.line_to(lightx*w,y0); c.line_to(lightx*w*.1,y0-.05); c.close_path(); c.set_source_rgb(*(Md if k<2 else Lt)); c.fill()
        c.restore()
    return g.over(img,al)
def save(nm,night,img,al,sky): 
    A=cv2.GaussianBlur(al.astype(np.float32),(0,0),.6); o=np.dstack([img[...,::-1],A*255]).clip(0,255).astype(np.uint8); cv2.imwrite(f'{nm}-{"night" if night else "day"}.png',o); bg=np.zeros_like(img)+hx(sky); return bg*(1-A[...,None])+img*A[...,None]
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.35,*col,a*.36); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
def pline(pts,n):   # smooth curve through points
    from scipy.interpolate import CubicSpline
    p=np.array(pts,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1))]; t=np.linspace(0,d[-1],n); return CubicSpline(d,p)(t),t

def greatwall(nights):
    from scipy.spatial import cKDTree
    ce=.0016; N,M=3300,1500; x,z=grid(N,M,ce); cam,hz=.235,72
    P=[(-.86,.10,.115),(-.62,.135,.15),(-.42,.20,.165),(-.235,.27,.215),(-.10,.36,.175),(.06,.43,.185),(.22,.50,.25),(.335,.60,.335),(.34,.76,.33),(.20,.90,.35),(.03,.99,.405),(-.10,1.10,.50),(-.27,1.20,.47),(-.45,1.33,.54),(-.62,1.50,.60),(-.80,1.72,.585),(-1.05,1.95,.66),(-1.4,2.1,.70)]
    Q=[(.335,.60,.335),(.50,.66,.29),(.68,.74,.33),(.86,.86,.42),(1.04,1.02,.46),(1.22,1.22,.49),(1.42,1.45,.60),(1.62,1.72,.66)]
    p1,s1=pline(P,5200); p2,s2=pline(Q,2600); pts=np.vstack([p1,p2]); ss=np.r_[s1,s2+50]
    nn=fbm(x.shape,300,5,6,True); n2=fbm(x.shape,70,9,5); 
    tr=cKDTree(pts[:,:2]); near=np.zeros_like(x)+9; idx=np.zeros(x.shape,int); d,i=tr.query(np.c_[x[::4,::4].ravel(),z[::4,::4].ravel()],workers=2); sh4=x[::4,::4].shape; d4=d.reshape(sh4).astype(np.float32); h4=pts[i,2].reshape(sh4).astype(np.float32); h4=cv2.GaussianBlur(h4,(0,0),5); d=cv2.resize(d4,(N,M),interpolation=cv2.INTER_CUBIC); hr=cv2.resize(h4,(N,M),interpolation=cv2.INTER_CUBIC)
    base=.045+.10*nn*sm(.0,.9,z)+.03*n2
    rg=fbm(x.shape,520,21,6,True)
    for bx,bz,bh,br in((-1.55,2.05,.74,1.0),(-.95,2.25,.66,.8),(-.15,2.25,.60,.8),(.62,2.2,.66,.8),(1.35,2.3,.62,.8),(2.2,2.1,.80,1.0),(-2.4,1.8,.8,.9)): r_=np.hypot((x-bx)/br,(z-bz)/(br*.62)); base=np.maximum(base,bh*np.exp(-r_*r_*2.1)*(.62+.72*rg)+.02*n2)
    rid=hr-.0-(d*(.62+.55*(nn-.4)))-.35*np.clip(d-.03,0,None)**1.4; h=np.maximum(base,rid+.018*(n2-.5)*np.clip(d*18,0,1)); h=cv2.GaussianBlur(h,(0,0),1.5); open('in.raw','wb').write(h.astype(np.float32).tobytes()+np.clip((d-.045)*30,0,1).astype(np.float32).tobytes()); subprocess.run(['./e','in.raw',str(N),str(M),'260000'],check=True); h=np.fromfile('in.raw',np.float32)[:N*M].reshape(M,N)
    # the wall itself: a flat top with battlements on both sides, stepping up the slope; square towers along it
    near=(d<.05)&(z>.05); jj=np.argwhere(near); dd,ii=tr.query(np.c_[x[near],z[near]],workers=2); s=ss[ii]; top=pts[ii,2]
    top=np.round(top/.0045)*.0045*.5+top*.5; hw,wh=.0195,.031; mat=np.zeros(x.shape,np.uint8); H1=h[near].copy(); m1=np.zeros(len(dd),np.uint8); on=dd<hw; H1[on]=(top+wh)[on]; m1[on]=1; par=on&(dd>hw-.0062); H1[par]+=.0095*((s[par]/.026)%1<.60)+.0045; m1[par]=2; mat[near]=m1; h[near]=H1; SS=np.zeros_like(x); SS[near]=s
    TW=[]
    for k,t in enumerate([(p1,.200,.046),(p1,.385,.042),(p1,.545,.044),(p1,.700,.043),(p1,.875,.045),(p2,.36,.042),(p2,.68,.044)]):
        q,f,w=t; k_=int(f*len(q)); 
        k_={0:np.argmin(np.hypot(p1[:,0]+.235,p1[:,1]-.27)),1:np.argmin(np.hypot(p1[:,0]-.335,p1[:,1]-.60)),2:np.argmin(np.hypot(p1[:,0]+.10,p1[:,1]-1.10)),3:np.argmin(np.hypot(p1[:,0]+.62,p1[:,1]-1.5)),4:np.argmin(np.hypot(p1[:,0]+.66,p1[:,1]-.13)),5:np.argmin(np.hypot(p2[:,0]-.86,p2[:,1]-.86)),6:np.argmin(np.hypot(p2[:,0]-1.42,p2[:,1]-1.45))}[k]; px,pz,ph=q[k_]; TW.append((px,pz,ph,w)); u,v=x-px,z-pz; an=.0; b=(np.abs(u)<w)&(np.abs(v)<w*.8); h[b]=ph+.088; mat[b]=3; e=b&((np.abs(u)>w-.006)|(np.abs(v)>w*.8-.006)); co=np.where(np.abs(np.abs(v)-w*.8)<.0062,u,v); h[e]+=.004+.013*(((co[e]+w)/.0205)%1<.6); mat[e]=4
        b2=(np.abs(u)<w*.60)&(np.abs(v)<w*.40); rf=ph+.088+.021+.021*np.clip(1-np.abs(v)/(w*.40),0,1); h[b2]=rf[b2] if np.ndim(rf) else rf; mat[b2]=5
    for night in nights:
        L=(-.86,.46,.10) if not night else (.7,.55,.15); a=run(h,ce,0,cam,hz,(L[0],L[1],-L[2])); m=a[...,0]>0; l,k=lam(a,L,.8); s_=a[...,6]; t=np.clip((l*.85+.12)*(.45+.55*s_),0,1); n=noise((H,W),7,1)*.6+noise((H,W),22,2)*.4; zz=a[...,2]; ph=a[...,8]; X_=a[...,7]
        gi=np.clip((X_/ce+N//2),0,N-1).astype(int); gj=np.clip(zz/ce,0,M-1).astype(int); mt=np.where(m,np.maximum.reduce([mat[np.clip(gj+q,0,M-1),gi] for q in(0,1,2,3)]),0); sv=SS[gj,gi]
        GR=['#24452c','#2f5a34','#3d7040','#54884a','#76a256','#9fbd68'] if not night else ['#0a1a2e','#0d2236','#122b40','#19374a','#234756','#345c66']; RK=['#5a5145','#75695a','#8f8270','#ab9d88','#c5b8a0'] if not night else ['#141c36','#1b2542','#24304f','#31405f','#43557a']
        c=ramp(np.clip(t*1.02+.22*(n-.5),0,1),GR); rk=sm(.60,.50,k+.12*(n-.5)); c=mixc(c,ramp(np.clip(t+.3*(n-.5),0,1),RK),rk*.75)
        ST=['#6b5a49','#8c7860','#b09a7a','#cfb994','#e6d4b0','#f6e8c9'] if not night else ['#1d1e38','#2b2944','#40384f','#5b4b56','#7d6358','#a5805f']
        ws=np.clip((l*.72+.26)*(.42+.58*s_),0,1); br=((np.floor(ph/.0032)%2)*.05-.02)+.07*(noise((H,W),4,8,2)-.5); st=ramp(np.clip(ws+br*(zz<.8),0,1),ST); wk=ramp(np.clip(ws+.10,0,1),ST); q=(mt>0); c=np.where(q[...,None],np.where(((mt==1)&(k>.8))[...,None],wk,st),c); roof=mt==5; c=np.where(roof[...,None],ramp(ws,['#4a4f55','#5d646a','#727a80','#8b9398'] if not night else ['#141a30','#1c2440','#283254','#384670']),c)
        hc=hx('#d3e6ee') if not night else hx('#33406f'); hk=lambda z_,h_:np.clip((z_-.42)*.40,0,.66)+np.clip((.24-h_)*1.5,0,.42)*np.clip((z_-.45)*2.2,0,1); d_=np.clip(hk(zz,a[...,1]),0,.84); d_=np.where(q,d_*.55,d_)
        pr=np.where(m&(mt==0),np.clip(.95-rk*.8,0,1)*np.clip(1.2-zz*.25,0,1),0); 
        PAL=(['#1f4429','#28522f','#2e5a2f'],['#3f7a3f','#4f8a45','#64963f'],['#6fa04c','#7fae54','#8ab857']) if not night else (['#081628','#0b1c30','#0d2234'],['#122e42','#17384a','#1c3f4e'],['#2c5560','#3a6670','#4a7478'])
        c=mixc(c,hc,d_); al=m.astype(np.float32); keep=(mt>0)
        c2,al2=trees(c,al,a,PAL,lambda z_,h_:(hc,min(.84,float(hk(z_,h_)))),90000,17,pr*.62,4,'mix',-1 if not night else 1,.50+.80*cv2.GaussianBlur(t.astype(np.float32),(0,0),3)); 
        # crowns never cover the wall behind them more than a little
        kp=cv2.GaussianBlur(cv2.erode(keep.astype(np.float32),np.ones((3,3))),(0,0),.8)[...,None]; c=c2*(1-kp)+c*kp; al=np.maximum(al,al2)
        g=Cv(); cc=g.c
        for px,pz,ph_,w in TW:   # arched windows on the tower fronts
            D=1+pz-w*.8; sc=1650/D; q0=proj(a,px,ph_+.05,pz-w*.8,cam,hz,.05)
            if not q0: continue
            for u in(-.62,-.21,.21,.62):
                X0=W/2+(px+u*w)/D*F; Y0=hz*5-(ph_+.046-cam)/D*F; ww,hh=.0052*sc,.020*sc; col=(1,.80,.42) if night else (.20,.15,.12); cc.move_to(X0-ww,Y0+hh*.5); cc.line_to(X0-ww,Y0-hh*.3); cc.arc(X0,Y0-hh*.3,ww,math.pi,0); cc.line_to(X0+ww,Y0+hh*.5); cc.close_path(); cc.set_source_rgba(*col,1 if pz<1 else .8); cc.fill()
            if night: glow(cc,W/2+px/D*F,hz*5-(ph_+.04-cam)/D*F,.13*sc,(1,.66,.28),.55)
        if night:
            for q_ in(p1,p2):
                last=-1; sl=np.r_[0,np.cumsum(np.hypot(*np.diff(q_[:,:2],axis=0).T))]
                for kk in range(len(q_)):
                    if sl[kk]-last<.046: continue
                    last=sl[kk]; px,pz,ph_=q_[kk]; o=proj(a,px,ph_+wh+.012,pz,cam,hz,.035)
                    if o: r_=.010*o[2]; glow(cc,o[0],o[1],r_*5.2,(1,.62,.24),.62); cc.arc(o[0],o[1],max(1.3,r_*.42),0,7); cc.set_source_rgb(1,.92,.66); cc.fill()
        c,al=g.over(c,al); 
        # mist lying in the valleys
        ms=noise((H,W),240,31,34)*.6+noise((H,W),90,32,18)*.4; mm=np.clip((ms-.40)*2.2,0,1)*np.clip((zz-.36)*3,0,1)*np.clip((.36-a[...,1])*4.2,0,1)*m; c=mixc(c,hx('#f3f8f8') if not night else hx('#46568c'),cv2.GaussianBlur(mm.astype(np.float32),(0,0),5)*(.74 if not night else .6)*(1-.7*keep))
        yield night,save('greatwall',night,c,al,'#9cc8e6' if not night else '#141f4c')


def erode(h,e,n):
    M,N=h.shape; open('in.raw','wb').write(h.astype(np.float32).tobytes()+e.astype(np.float32).tobytes()); subprocess.run(['./e','in.raw',str(N),str(M),str(n)],check=True); return np.fromfile('in.raw',np.float32)[:N*M].reshape(M,N)
def polar(x,z,cx,cz,seed,ka=11,kr=7,o=4):   # ribs and gullies running down from a summit
    r=np.random.default_rng(seed); th=np.arctan2(z-cz,x-cx); rr=np.hypot(x-cx,z-cz); out=0;a=.5;kk=0
    for i in range(o):
        A,B=int(ka*2**i),int(kr*2**i)+3; T=r.random((B,A)).astype(np.float32); T=np.hstack([T,T[:,:3]]); q=cv2.remap(T,((th+np.pi)/(2*np.pi)*A+.6*np.sin(rr*9+i)).astype(np.float32)%A,np.minimum(rr*kr*2**i*.5,B-2).astype(np.float32),cv2.INTER_LINEAR); q=1-np.abs(2*q-1); out=out+a*q; kk+=a; a*=.55
    return out/kk
def yosemite(nights):
    ce=.0018; N,M=4000,1560; x,z=grid(N,M,ce); cam,hz=.30,41; n1=fbm(x.shape,150,3,5); n2=fbm(x.shape,30,8,4); n3=fbm(x.shape,420,15,5,True); u_=x/(1+z)
    h=.012+.02*n1+.40*sm(.40,.95,np.abs(u_+.02))*sm(.2,.8,z)*(.7+.6*n1); wob=(n1-.5)*.16+(n2-.5)*.045
    def cliff(ed,top,wall,tal=.13,sp=.11):
        global_h=np.where(ed>0,top*np.clip(ed/wall,0,1)**.42,0); return np.maximum(global_h,(tal+.05*n2)*np.exp(np.minimum(ed,0)/sp)*(ed<=0))
    # El Capitan: two great faces meeting at the Nose
    ed=np.minimum(np.minimum(z-(1.06+(-.80-x)*.16),((-.78-x)*.5+(z-1.06)*.25)/.56)+wob,(1.62+(n1-.5)*.3-z)*1.0); top=.525+.03*np.clip(-.8-x,0,1)+.05*np.clip(z-1.2,0,1)+.035*(n1-.5)*2; h=np.maximum(h,cliff(ed,top,.032))
    ed=np.minimum(z-(1.72+(-.62-x)*.1),((-.60-x)*.6+(z-1.72)*.3)/.67)+wob*1.4; h=np.maximum(h,cliff(ed,.30+.20*(n1-.4),.10))   # the Three Brothers beyond it
    # Clouds Rest across the head of the valley
    r_=np.abs((z-2.62)/.30); h=np.maximum(h,(.335+.13*np.exp(-((x-.04)/.24)**2)+.05*n3)*np.clip(1-r_**1.8,0,1))
    # Half Dome: a round back, and a face cut clean away on the valley side
    dx,dz=(x-.40)/.37,(z-2.30)/.30; rr=np.abs(dx)**2.2+np.abs(dz)**2.2; dome=.28+.365*np.clip(1-rr,0,1)**.60; face=np.minimum(dx+.34+(n1-.5)*.10,dz*.2+dx*.9+.42)
    dome=np.where(rr<1.0,np.where(face>0,dome*np.clip(.55+.45*np.clip(face/.10,0,1)**.4,0,1),.33*(1-.2*rr)),0); h=np.maximum(h,np.where(rr<1,dome,(.30)*np.exp(-(np.sqrt(rr)-1)*2.4)))
    # Sentinel Rock and the ridge behind it, then the three Cathedral Rocks climbing to the right
    dx,dz=(x-.70)/.10,(z-1.95)/.12; h=np.maximum(h,.40*np.clip(1-np.abs(dx)**1.4-np.abs(dz)**1.5+.3*(n2-.5),0,1)**.45); r_=np.hypot((x-1.25)/.55,(z-2.05)/.30); h=np.maximum(h,.41*np.clip(1-r_**2+(n1-.5)*.6,0,1)**.5)
    for cx,cz,rx,rz,ht in((.90,1.52,.17,.17,.44),(1.20,1.42,.23,.20,.545),(1.60,1.34,.30,.24,.62),(2.15,1.24,.36,.3,.66)): q=np.abs((x-cx)/rx)**2.2+np.abs((z-cz)/rz)**2.2+(n1-.5)*.9+(n2-.5)*.22; h=np.maximum(h,ht*np.clip(1-q,0,1)**.38); h=np.maximum(h,(.17+.05*n2)*np.exp(-np.clip(np.sqrt(np.maximum(q,0))-1,0,None)*2.6))
    ed=np.minimum(z-1.03-(x-1.1)*.12,(x-1.02)-(z-1.03)*.3)+wob*.5; h=np.maximum(h,cliff(ed,.375+.05*n1+.14*np.clip(x-1.30,0,1),.028,.12,.10))   # the hanging valley the waterfall leaps from
    e=np.clip((h-.02)*8,0,1)*.35; h=erode(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.1),e,160000)
    for night in nights:
        L=(-.84,.46,.36) if not night else (.80,.52,.24); a=run(h,ce,0,cam,hz,(L[0],L[1],-L[2])); m=a[...,0]>0; l,k=lam(a,L,.75); s_=a[...,6]; zz=a[...,2]; ph=a[...,8]; hh=a[...,1]
        st=noise((H,W),5,41,60)*.5+noise((H,W),15,42,110)*.5; n=noise((H,W),9,1)*.5+noise((H,W),30,2)*.5; t=np.clip((l*.90+.06)*(.42+.58*s_)+.46*(st-.5)*(k<.75)+.12*(n-.5),0,1)*(.94 if not night else .80)
        RK=['#5d6478','#79809a' if 0 else '#7a8094','#9c9da6','#bdb8b2','#dcd3c4','#f4ead8'] if not night else ['#141f45','#1d2b58','#2a3c70','#40558c','#6880b2','#a4b8dc']
        GR=['#1c3a2c','#25492f','#315a35','#44713e','#5f8d49','#86ab58'] if not night else ['#071427','#0a1a31','#0f223b','#152c47','#1d3954','#2b4c66']
        flat=sm(.60,.80,k+.12*(n-.5)); low=sm(.30,.12,hh+.10*(n-.5)); gw=np.clip(flat*low,0,1); c=mixc(ramp(t,RK),ramp(np.clip(t+.05,0,1),GR),gw)
        stn=np.clip((st-.66)*5,0,1)*(k<.6)*.32; c=mixc(c,hx('#4a4a58') if not night else hx('#101a3a'),stn)   # dark water streaks down the faces
        hc=hx('#c3d8ea') if not night else hx('#2c4684'); hk=lambda z_,h_:np.clip((z_-1.0)*.34,0,.50)+np.clip((.10-h_)*1.6,0,.16)*np.clip((z_-1.0)*2,0,1); c=mixc(c,hc,np.clip(hk(zz,hh),0,.8)); al=m.astype(np.float32)
        PAL=(['#173626','#1c3f2b','#214630'],['#2c5c37','#356a3d','#2f6244'],['#5a8a47','#6b9b50','#4f8450']) if not night else (['#050f20','#071529','#081a30'],['#0f2440','#13304a','#122a48'],['#28486a','#335878','#22405f'])
        pr=np.clip(gw*1.1,0,1)*np.clip(1.15-zz*.36,0,1)*m*np.where(hh>.30,np.where(zz>2,0,.22),1); mead=(np.abs(a[...,7]/(1+zz)+.03-.05*np.sin(zz*7))<.045+.05*n)&(hh<.06); pr=np.where(mead,pr*.05,pr); c=np.where(mead[...,None],ramp(np.clip(t+.1,0,1),['#5b8a3e','#79a34a','#9cbf5c'] if not night else ['#122b45','#183652','#214462']),c)
        c,al=trees(c,al,a,PAL,lambda z_,h_:(hc,min(.8,float(hk(z_,h_)))),130000,21,pr*.85,6,'pine',-1 if not night else 1,.58+.70*cv2.GaussianBlur(t.astype(np.float32),(0,0),3))
        g=Cv(); cc=g.c; r=np.random.default_rng(4)   # Bridalveil: a thin white fall that frays into mist
        X0=(727-284)*5; q_=np.nonzero((a[:,int(X0),1]>.30)&(a[:,int(X0),2]<1.16)&(a[:,int(X0),0]>0))[0]; Yt=float(q_.min()+2) if len(q_) else 250.; Yb=min(Yt+190,430.); wh_=(1,1,1) if not night else (.74,.84,1)
        glow(cc,X0,Yb-6,40,wh_,.5)
        for q in range(130):
            u=r.random(); y0=Yt+(Yb-Yt)*u; ln=r.uniform(14,46); w_=2.6+9*u**1.4; x_=X0+r.normal(0,1)*w_*.42+5*math.sin(u*3)*u; cc.move_to(x_,y0); cc.line_to(x_+r.uniform(-1.4,1.4),min(Yb,y0+ln)); cc.set_line_width(r.uniform(.9,2.6)); cc.set_source_rgba(*wh_,r.uniform(.30,.85)*(1-.35*u)); cc.stroke()
        cc.move_to(X0-3,Yt); cc.curve_to(X0-2,Yt+30,X0-2,Yt+70,X0-1,Yb-20); cc.set_line_width(5); cc.set_source_rgba(*wh_,.75); cc.stroke()
        for k in range(3):   # the Merced showing between the trees
            X1,Y1,L1=((1205,424,90),(1330,440,130),(1130,411,56))[k]; cc.move_to(X1-L1,Y1); cc.curve_to(X1-L1*.4,Y1-7,X1+L1*.3,Y1+6,X1+L1,Y1-2); cc.curve_to(X1+L1*.4,Y1+10,X1-L1*.4,Y1+3,X1-L1,Y1); cc.close_path(); cc.set_source_rgb(*(hx('#8fc3dc' if not night else '#4a6eb0')/255)); cc.fill()
        c,al=g.over(c,al); ms=noise((H,W),260,31,26)*.6+noise((H,W),80,32,14)*.4; mm=np.clip((ms-.44)*2.4,0,1)*np.clip((zz-1.1)*4,0,1)*np.clip((.17-hh)*8,0,1)*m; c=mixc(c,hx('#eef5fa') if not night else hx('#4a64a4'),cv2.GaussianBlur(mm.astype(np.float32),(0,0),5)*.55)
        yield night,save('yosemite',night,c,al,'#7db8e8' if not night else '#0d1a44')

def lunar(nights):
    ce=.0016; N,M=4200,1500; x,z=grid(N,M,ce); cam,hz=.17,61; r=np.random.default_rng(12); n1=fbm(x.shape,420,3,5); n2=fbm(x.shape,40,8,4)
    n3=fbm(x.shape,640,22,4); h=.035*n1+.006*n2
    for bx,bz,bh,bw,bd in((-1.9,1.95,.52,.95,.34),(-1.15,2.12,.40,.60,.26),(-.55,2.2,.24,.55,.22),(.35,2.22,.20,.60,.20),(1.05,2.1,.38,.62,.26),(1.75,1.95,.50,.80,.34),(2.7,1.8,.40,.8,.4),(-2.8,1.8,.5,.8,.4)): q=((x-bx)/bw)**2+((z-bz)/bd)**2; h=np.maximum(h,bh*np.clip(1-q*.55,0,1)**1.25*(.58+.85*n3)+.02*n1)
    def crater(cx,cz,R,dp):
        i0,i1=max(0,int((cx-2.2*R)/ce)+N//2),min(N,int((cx+2.2*R)/ce)+N//2); j0,j1=max(0,int((cz-2.2*R)/ce)),min(M,int((cz+2.2*R)/ce))
        if i1-i0<3 or j1-j0<3: return
        X_,Z_=x[j0:j1,i0:i1],z[j0:j1,i0:i1]; q=np.hypot(X_-cx,Z_-cz)/R*(1+.10*(n2[j0:j1,i0:i1]-.5)); h[j0:j1,i0:i1]+=dp*np.where(q<1,(q**2.6-1)*1.0+.30*q**6,.30*np.exp(-(q-1)*3.6))
    for cx,cz,R in((-.55,1.02,.24),(.52,1.10,.28),(-1.25,1.25,.26),(0,1.42,.24),(1.35,1.30,.25),(-.05,.92,.10),(.98,.92,.12),(-.95,.90,.10),(-.62,1.62,.20),(.75,1.66,.22),(-1.7,1.0,.2),(1.9,1.0,.22)): crater(cx,cz,R,R*.30)
    for _ in range(1500): R=.006+.05*r.random()**5; crater(r.uniform(-3,3),r.uniform(.05,2.1),R,R*.26)
    h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.3)
    for night in nights:
        L=(-.90,.36,.16) if not night else (.78,.46,.12); a=run(h,ce,0,cam,hz,(L[0],L[1],-L[2])); m=a[...,0]>0; l,k=lam(a,L,.95); s_=a[...,6]; zz=a[...,2]; n=noise((H,W),6,1)*.5+noise((H,W),26,2)*.5
        t=np.clip((l*1.06+.06)*(.24+.76*s_)+.09*(n-.5),0,1) if not night else np.clip((l*.80+.05)*(.40+.60*s_)+.08*(n-.5),0,1)
        c=ramp(t,['#23262f','#3a3d47','#5d6068','#85868b','#adacac','#d2cfca','#f1ede5'] if not night else ['#0a1024','#101a38','#18264c','#233664','#34507f','#5377a6','#86abd0'])
        yield night,save('lunar',night,c,m.astype(np.float32),'#05070f')

def matter(c,night):   # the Matterhorn from Zermatt: the lit east face, the shadowed north face, and the Hornli ridge between them
    r=np.random.default_rng(8); X0,Y0,S=(546-284)*5,4.6*5,5
    Lp=[(0,0),(-1.4,2.6),(-4.4,6),(-6,10.6),(-10,14.8),(-11.6,20),(-17,25),(-20,31),(-27.6,37.4),(-34,43),(-43,50),(-55,58),(-70,68),(-88,78)]; Rp=[(0,0),(1.6,.5),(3.6,2.6),(5.6,3.6),(6.4,8.4),(9.6,12.4),(10.2,18),(14.8,22.8),(16.6,29),(23.6,35),(28,41.6),(37.6,48),(46,55.6),(60,64),(74,71),(88,78)]; Mp=[(0,0),(1.2,3),(-.4,7.6),(2.2,12),(1.4,18),(3.8,23.6),(2.4,30),(6.4,36),(5.4,43),(10,50),(9,57),(14,65),(17,78)]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); Y=(yy-Y0)/S; X=(xx-X0)/S; Y_=Y[:,0]; wd=1.0; A_=lambda L_:np.interp(Y_,[p[1] for p in L_],[p[0]*wd for p in L_])[:,None]
    j1=fbm((H,W),26,81,4)-.5; l_,m_,r_=A_(Lp)+j1*(.9+.02*Y),A_(Mp)+(fbm((H,W),22,82,4)-.5)*(2+.05*Y),A_(Rp)+(fbm((H,W),26,83,4)-.5)*(.9+.02*Y); inside=(X>l_)&(X<r_)&(Y>0)&(Y<76); al=cv2.GaussianBlur(inside.astype(np.float32),(0,0),.7); out=np.zeros((H,W,3),np.float32)
    n=noise((H,W),7,84)*.5+noise((H,W),24,85)*.5; tb=lambda sd,a,b:np.random.default_rng(sd).random((b,a)).astype(np.float32)
    for side in(0,1):
        u=(X-l_)/np.maximum(m_-l_,.2) if side==0 else (X-m_)/np.maximum(r_-m_,.2); u=np.clip(u,0,1); rb=0;a=.5
        for o in range(4): q=tb(90+side*9+o,80,60); f=6*1.9**o; g=cv2.remap(q,(u*f+1+.25*o).astype(np.float32),(Y*.016*1.7**o+1).astype(np.float32),cv2.INTER_CUBIC); rb=rb+a*(1-np.abs(2*g-1)); a*=.56
        gx=cv2.GaussianBlur(cv2.Sobel(cv2.GaussianBlur(rb.astype(np.float32),(0,0),1.6),cv2.CV_32F,1,0,ksize=3),(0,0),1.0); gx=gx/(gx[inside].std()+1e-6)
        t=np.clip((.70 if side==0 else .24)+gx*(.13 if side==0 else .09)+.16*(n-.5)-.12*(rb-.5),0,1)
        q=tb(130+side,120,40); sk=cv2.remap(q,(u*13+3).astype(np.float32),(Y*.30+2+u*3.4).astype(np.float32),cv2.INTER_CUBIC)*.6+cv2.remap(q,(u*34+9).astype(np.float32),(Y*.62+4).astype(np.float32),cv2.INTER_CUBIC)*.4; sn=(sk-.60)*1.0+(.55-rb)*.42+(n-.5)*.85+(Y/75-.40)*.44; sm_=np.clip(sn/.04,0,1)*np.clip((Y-3)/3,0,1)
        RK=((['#7d7478','#978a8a','#b3a39c','#cdbbae','#e6d5c4'] if side==0 else ['#3c4668','#4a5678','#5c6888','#707b98','#8a93ac']) if not night else (['#29447e','#365593','#4a6caa','#6386c0','#85a6d6'] if side==0 else ['#0f1c46','#142454','#1b2e64','#243a76','#2f498a']))
        SN=((['#d9cdd0','#f0dfd0','#fdeeda','#fff6e8','#fffdf8'] if side==0 else ['#8494bf','#97a8d0','#adbde0','#c3d0ec','#d8e2f4']) if not night else (['#86a6da','#a2bfe8','#bcd4f4','#d2e4fb','#e6f1ff'] if side==0 else ['#2f4a8c','#3a589c','#4869ae','#587bc0','#6c8ed0'])); cc=mixc(ramp(np.clip(t,0,1),RK),ramp(np.clip(t+.12,0,1),SN),sm_); w=(X<m_) if side==0 else (X>=m_); out[w]=cc[w]
    rd=np.clip(1-np.abs(X-m_)/.55,0,1)*(Y>1)*.45; out=mixc(out,hx('#fff1da') if not night else hx('#d5e3fb'),rd); cap=np.clip(1-(Y-.3-np.abs(X)*.35)/1.0,0,1)*(Y<1.8); out=mixc(out,hx('#ffffff') if not night else hx('#e2ecff'),cap)
    b=np.dstack([out[...,::-1]*al[...,None],al*255]).clip(0,255).astype(np.uint8).tobytes(); matter.k=bytearray(b); c.set_source_surface(C.ImageSurface.create_for_data(matter.k,C.FORMAT_ARGB32,W,H,W*4)); c.paint()
def swissalps(nights):
    ce=.0016; N,M=4200,1500; x,z=grid(N,M,ce); cam,hz=.17,74; n1=fbm(x.shape,170,3,5); n2=fbm(x.shape,36,8,4); n3=fbm(x.shape,330,15,6,True)
    # Matterhorn: four faces, one ridge toward us, steepening to a crooked tip
    px,pz,HT,R=0.0,1.36,.690,.455; w1=.05*(n1-.5); u,v=x-px+w1,z-pz+.05*(fbm(x.shape,170,77,5)-.5); u=u-.030*np.exp(-np.hypot(u,v)*9); an=math.radians(38); U,V=u*math.cos(an)+v*math.sin(an),-u*math.sin(an)+v*math.cos(an)
    d=np.maximum(np.maximum(U*1.0,-U*.96),np.maximum(V*.98,-V*1.06))*.82+.18*np.hypot(U,V)*1.15; q=np.clip(d/R,0,1); g_=polar(x,z,px,pz,5,13,9); mt=HT*(1-(q**.93+.10*np.sin(np.clip(q*3.4,0,1)*np.pi)*(1-q)))*(1-.42*np.clip(q*3.2,0,1)*(g_-.42)); mt=np.maximum(mt,.30*np.exp(-np.clip(d-R*.55,0,None)*4.2)*(d<1.2)*(1-.5*np.clip(q*3.2,0,1)*(g_-.42))); mt=np.where(d<1.1,mt+.03*(n2-.5)*np.clip(q*5,0,1),0)
    h=.02+.03*n1
    wx=x+.34*(fbm(x.shape,300,91,4)-.5); wz=z+.30*(fbm(x.shape,300,92,4)-.5); R1=fbm(x.shape,300,33,6,True); env=np.exp(-((wz-2.02)/.30)**2)*(.30+.34*sm(.35,1.6,np.abs(x))); h=np.maximum(h,env*(.42+1.05*R1))
    for bx,bz,bh,bx1,bz1 in((-1.70,1.98,.52,.80,.42),(-1.02,2.1,.42,.62,.34),(1.12,2.1,.44,.62,.36),(1.86,1.96,.55,.84,.44),(-2.5,1.8,.6,.8,.5),(2.7,1.8,.6,.8,.5)):
        w_=np.clip(np.hypot((wx-bx)/bx1,(wz-bz)/bz1),0,1); g2=polar(wx,wz,bx,bz,int(abs(bx)*100)%997,7,5); h=np.maximum(h,bh*(1-w_)**1.12*(1-.75*np.clip(w_*3,0,1)*(g2-.42))+env*.35*R1*(w_<1))
    h=np.maximum(h,mt*.0+.150*np.exp(-(x*x*.8+(z-1.4)**2*9)*2))
    for bx,bz,bh,bw in((-1.25,1.0,.30,.70),(1.30,1.02,.32,.72),(-.55,1.12,.19,.5),(.62,1.12,.19,.5),(-2.2,.9,.42,.8),(2.2,.9,.42,.8)): h=np.maximum(h,bh*np.exp(-(((x-bx)/bw)**2+((z-bz)/.26)**2)*2)*(.75+.5*n1))   # green shoulders
    h=erode(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.0),np.clip((h-.12)*6,0,1)*.75,330000)
    for night in nights:
        L=(-.90,.42,.16) if not night else (-.84,.50,.18); a=run(h,ce,0,cam,hz,(L[0],L[1],-L[2])); m=a[...,0]>0; l,k=lam(a,L,.72); s_=a[...,6]; zz=a[...,2]; hh=a[...,1]; n=noise((H,W),8,1)*.5+noise((H,W),28,2)*.5; l=cv2.bilateralFilter(l.astype(np.float32),9,.2,5); t=np.clip((l*1.05-.02)*(.38+.62*s_)-np.clip(a[...,5]*.10,-.08,.08)+.06*(n-.5),0,1)
        SN=['#7488ba','#93a6d0','#b9c6e2','#dfe3ee','#fbf1e4','#fffaf0'] if not night else ['#1a2a5c','#263b74','#39548f','#5877b2','#87a4d6','#c6d8f4']
        RK=['#3c4258','#51566c','#6e6e7c','#928a88','#b9a792','#dcc3a0'] if not night else ['#0d1634','#131f43','#1c2b55','#293c6b','#3b5284','#587199']
        GR=['#23502f','#2f6536','#3f7d3d','#5a9a45','#7fb84f','#a9d062'] if not night else ['#081a30','#0c2139','#112a43','#173550','#20435f','#2f586f']
        isM=(np.hypot(a[...,7]-px,zz-pz)<.56)&(hh>.15); bn=noise((H,W),30,61,11)*.45+noise((H,W),11,62,7)*.35+noise((H,W),5,63)*.2
        sl=np.clip((hh-.235+.15*(n-.5))/.03,0,1)*np.clip((k-.42+.24*(n-.5)+.10*np.clip((hh-.4)*2,0,1))/.03,0,1); sl=np.where(isM,np.clip((bn-.62-.16*np.clip((hh-.40)*3,-1,1)+1.2*(k-.44)+np.clip(a[...,5]*.10,-.10,.12))/.03,0,1)*np.clip((hh-.215)/.03,0,1),sl); gl=np.clip((.185-hh+.07*(n-.5))/.014,0,1); c=mixc(ramp(t,RK),ramp(t,SN),sl); c=mixc(c,ramp(np.clip(t+.08,0,1),GR),gl)
        isM=isM&False
        hc=hx('#c9ddf0') if not night else hx('#2f4688'); mh=np.exp(-((a[...,7]-px)/.62)**4)*(zz<1.75)*(hh>.16); hk=np.clip((zz-.6)*.34,0,.52)*(1-.62*mh)+np.clip((.22-hh)*1.2,0,.2)*np.clip((zz-.7)*3,0,1); c=mixc(c,hc,np.clip(hk,0,.8)); al=m.astype(np.float32); G5=Cv(); matter(G5.c,night); G5.sf.flush(); T5=np.frombuffer(G5.b,np.uint8).reshape(H,W,4).astype(np.float32); A5=T5[...,3]/255*((a[...,0]==0)|(zz>1.52)); na=A5+al*(1-A5); c=(T5[...,2::-1]/np.maximum(T5[...,3:]/255,1e-3)*A5[...,None]+c*(al*(1-A5))[...,None])/np.maximum(na,1e-3)[...,None]; al=na
        PAL=(['#17402a','#1c4a2f','#1f4f38'],['#2c6a3c','#357741','#2f7046'],['#5f9a4a','#74ab52','#549150']) if not night else (['#050f20','#071529','#081a30'],['#0e2440','#12304a','#122c48'],['#23485f','#2f5a70','#1f4058'])
        pr=gl*(noise((H,W),60,51,20)*.7+noise((H,W),20,52)*.3>.52)*np.clip((zz-.30)*5,0,1)*np.clip(1.3-zz*.5,0,1)*m; c,al=trees(c,al,a,PAL,lambda z_,h_:(hc,min(.7,float(np.clip((z_-.6)*.34,0,.5)))),70000,13,pr*.95*(zz<1.52),6,'pine',-1,.62+.6*cv2.GaussianBlur(t.astype(np.float32),(0,0),3))
        yield night,save('swissalps',night,c,al,'#6fb0e4' if not night else '#101c4a')

if __name__=='__main__':
    T=[int(q) for q in os.environ.get('T','0,1').split(',')]
    for nm in sys.argv[1:]:
        for night,p in globals()[nm](T): cv2.imwrite(f'/tmp/T-{nm}-{night}.png',p[...,::-1])
