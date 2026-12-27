import subprocess,numpy as np,cv2,sys
hexc=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.float32)
def run(name,peaks,seed,drops,ridge,F,cam,hz,far,W=5440,H=500):
    open(name+'.txt','w').write('\n'.join(' '.join(map(str,p)) for p in peaks)); subprocess.run(['./t',name+'.txt',name+'.raw',*map(str,(seed,drops,ridge,W,H,F,cam,hz,far))],check=True); return np.fromfile(name+'.raw',np.float32).reshape(H,W,6)
def ramp(t,cols):  # flat steps of tone with a narrow blend, so it reads as painted, not photographed
    n=len(cols); t=np.clip(t,0,.9999)*n; i=np.floor(t).astype(int); fr=np.clip((t-i-.38)/.24,0,1); C=np.array([hexc(c) for c in cols]); j=np.minimum(i+1,n-1)
    lo=C[i]; hi=C[j]; return lo+(hi-lo)*fr[...,None]*1.0
def noise(shape,s,seed):
    r=np.random.default_rng(seed); q=r.random((int(shape[0]/s)+3,int(shape[1]/s)+3)).astype(np.float32); return cv2.resize(q,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC)
VS=.62
def nrm(l,m): p,q=np.percentile(l[m],[9,86]); return (l-p)/(q-p)
def light(a,L):
    nx,nz=a[...,3]*VS,a[...,4]*VS; k=1/np.sqrt(1+nx*nx+nz*nz); L=np.array(L)/np.linalg.norm(L); return (nx*L[0]+L[1]+nz*L[2])*k,k
def summit(night):
    P=[(.04,1.0,.535,.92,.66),(-.36,1.05,.62,.70,.5),(.47,1.1,.64,.70,.5),(-.72,1.0,.56,.6,.5),(.86,1.0,.50,.6,.5),(-.14,.80,.47,.40,.34),(.27,.82,.46,.40,.34),(-1.1,1.1,.6,.6,.5),(1.25,1.1,.50,.6,.5),(-.52,.52,.22,.5,.3),(.60,.52,.24,.5,.3),(.02,.46,.17,.6,.26),(1.65,1.0,.46,.7,.5),(2.1,1.1,.52,.7,.5),(2.7,1.0,.45,.7,.5),(-1.55,1.1,.5,.7,.5),(-2.05,1.0,.45,.7,.5),(-2.6,1.1,.5,.7,.5)]
    a=run('summit',P,11,120000,.42,1650,.05,415,1.9); m=a[...,0]>0; hh=a[...,1]; z=a[...,2]; l,k=light(a,(-.92,.42,-.30)); l=cv2.bilateralFilter(l.astype(np.float32),11,.22,6); n=noise(l.shape,9,1)*.5+noise(l.shape,26,2)*.5; cu=np.clip(cv2.GaussianBlur(a[...,5],(0,0),1.2)*.45,-.10,.10); t=np.clip(nrm(l,m)-cu,0,1)
    SN=['#4f74ad','#6d92c6','#93b3dc','#bdd4ee','#e2eefb','#ffffff'] if not night else ['#16264f','#21376a','#314f8a','#4a6fae','#7397d0','#b4cdf2']
    RK=['#36435f','#465573','#5c6b88','#7a879f','#9aa3b3','#bcc0c6'] if not night else ['#0d1731','#121f40','#1a2a52','#253966','#344d80','#4a689f']
    FO=['#1b3b33','#234a3c','#2d5b45','#3a6d4c','#4b8055','#5f9360'] if not night else ['#08142a','#0a1a30','#0d2137','#112a40','#17344b','#1e3f58']
    snow=ramp(t,SN); rock=ramp(t*.95,RK); fo=ramp(np.clip(t*.8+.25*noise(l.shape,5,4)-.1,0,1),FO)
    sl=np.clip((hh-.165+.13*(n-.5))/.02,0,1)*np.clip((k-.53+.20*(n-.5)+.20*np.clip((hh-.30)*3,0,1))/.02,0,1); fl=np.clip((.115-hh+.06*(n-.5))/.012,0,1)
    c=rock*(1-sl[...,None])+snow*sl[...,None]; c=c*(1-fl[...,None])+fo*fl[...,None]
    hz=hexc('#a9cdec') if not night else hexc('#2a4a86'); d=np.clip((z-.45)*.42,0,.55)+np.clip((.24-hh)*1.1,0,.3)*np.clip((z-.5)*3,0,1); c=c*(1-d[...,None])+hz*d[...,None]
    return c,m,a
def island(night):
    P=[(-.62,.9,.40,.62,.5),(-.30,.86,.36,.46,.4),(-1.0,.8,.40,.6,.5),(-.05,1.0,.21,.42,.36),(.66,1.1,.36,.56,.46),(.98,.95,.40,.6,.5),(.38,1.2,.21,.42,.36),(1.4,.9,.42,.6,.5),(-1.45,.9,.42,.6,.5),(1.9,1,.4,.7,.5),(2.5,1,.42,.7,.5),(-2,1,.4,.7,.5),(-2.6,1,.4,.7,.5)]
    a=run('island',P,29,180000,.40,1500,.015,352,1.9); m=(a[...,0]>0)&(a[...,1]>.0125); hh=a[...,1]; z=a[...,2]; l,k=light(a,(.8,.45,-.35) if night else (-.86,.45,-.34)); l=cv2.bilateralFilter(l.astype(np.float32),11,.22,6); n=noise(l.shape,8,1)*.5+noise(l.shape,24,2)*.5; cu=np.clip(cv2.GaussianBlur(a[...,5],(0,0),1.2)*.6,-.12,.12); t=np.clip(nrm(l,m)*.92-cu+.06*(n-.5),0,1)
    GR=['#17503f','#1f6547','#2c7d4c','#449652','#68b05a','#9ccb69'] if not night else ['#0a1733','#0d203d','#123049','#184052','#22525a','#3a6b66']
    CL=['#4a4038','#5f5044','#7a6552','#957c63','#b0967a','#c9b297'] if not night else ['#15162f','#1d1d3a','#292845','#383551','#4c465f','#665a70']
    g=ramp(t,GR); r=ramp(t,CL); s=np.clip((.55-k+.2*(n-.5))/.02,0,1)[...,None]*.8; c=g*(1-s)+r*s
    hz=hexc('#a5d8ee') if not night else hexc('#8a4a78'); d=np.clip((z-.35)*(.55 if not night else .34),0,.6); c=c*(1-d[...,None])+hz*d[...,None]
    return c,m,a
def grove(img,a,night):   # tiny trees on the lower slopes: thick at the foot, thinning as they climb, none on the heights. smaller the further away
    import cairocffi as C,math
    H,W=a.shape[:2]; r=np.random.default_rng(5); b=bytearray(np.zeros((H,W,4),np.uint8).tobytes()); sf=C.ImageSurface.create_for_data(b,C.FORMAT_ARGB32,W,H,W*4); c=C.Context(sf); X=r.integers(4,W-4,90000); Y=r.integers(4,H-2,90000); o=np.argsort(-a[Y,X,2]); T=[]
    dk,md,lt=[[tuple(v/255 for v in hexc(k)) for k in g] for g in ((['#0d3a2c','#114534','#0f3f38'],['#1d6340','#2a7446','#227048'],['#4fa050','#6fb95a','#8bca62']) if not night else (['#050f22','#08152a','#0a1830'],['#0e2438','#123042','#152c46'],['#28505a','#336068','#4a6f74']))]
    for x,y in zip(X[o],Y[o]):
        p=a[y,x]
        if p[0]<=0 or not .010<p[1]<.17: continue
        t=(p[1]-.010)/.16; 
        if r.random()>.62*(1-t)**2.2+.012: continue
        z=p[2]; s=17*(1-.45*t)/(1+z)*r.uniform(.72,1.25); hz=min(.6,max(0,(z-.35)*(.55 if not night else .34))); f=tuple(v/255 for v in hexc('#a5d8ee' if not night else '#8a4a78')); q=lambda k:tuple(v+(g-v)*hz*.85 for v,g in zip(k,f)); D,M,L=q(dk[r.integers(3)]),q(md[r.integers(3)]),q(lt[r.integers(3)]); T.append(s)
        c.save(); c.translate(float(x),float(y)); c.scale(s,s); c.rectangle(-.06,-.45,.12,.5); c.set_source_rgb(*D); c.fill()
        if r.random()<.22:   # a palm: bent stem and a little star of leaves
            for k in range(6): an=-math.pi*(k/5); c.move_to(0,-1.15); c.curve_to(math.cos(an)*.4,-1.35+math.sin(an)*.3,math.cos(an)*.7,-1.25+math.sin(an)*.2,math.cos(an)*.78,-.95+math.sin(an)*.35); c.set_line_width(.2); c.set_source_rgb(*(L if (k<3)==night else M)); c.stroke()
            c.move_to(0,0); c.line_to(0,-1.15); c.set_line_width(.12); c.set_source_rgb(*D); c.stroke()
        else:   # a rounded crown: shade, body, sunlit side
            for dx,dy,rr,k in ((.05,-.55,.52,D),(-.04,-.66,.46,M),((.16 if night else -.17),-.80,.25,L)): c.arc(dx,dy,rr,0,7); c.set_source_rgb(*k); c.fill()
        c.restore()
    sf.flush(); t=np.frombuffer(b,np.uint8).reshape(H,W,4).astype(np.float32); al=t[...,3:]/255; img=img.astype(np.float32); A=img[...,3:]/255; na=al+A*(1-al); col=(t[...,:3]+img[...,:3]*A*(1-al))/np.maximum(na,1e-3); return np.dstack([col,na*255]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    for nm,fn in (('summit',summit),('island',island)):
        for night in (0,1):
            c,m,_=fn(night); A=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7); o=np.dstack([c[...,::-1],A*255]).clip(0,255).astype(np.uint8); o=grove(o,_,night) if nm=='island' else o; cv2.imwrite(f'{nm}-{"night" if night else "day"}.png',o)
            bg=np.zeros_like(c)+(hexc('#8cc2ea') if not night else hexc('#14285c')); q=bg*(1-A[...,None])+c*A[...,None]; cv2.imwrite(f'/tmp/T-{nm}-{night}.png',q[...,::-1])
