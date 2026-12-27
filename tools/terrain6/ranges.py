# Mountains behind Seattle, Denver, Salt Lake City, Los Angeles and San Francisco, made with the Swiss Alps sculptor. python3 ranges.py <name...>. Original artwork.
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../terrain5'); from sculpt import *
os.chdir(D)
AL=dict(SN=(['#7488ba','#93a6d0','#b9c6e2','#dfe3ee','#fbf1e4','#fffaf0'],['#1a2a5c','#263b74','#39548f','#5877b2','#87a4d6','#c6d8f4']),RK=(['#3c4258','#51566c','#6e6e7c','#928a88','#b9a792','#dcc3a0'],['#0d1634','#131f43','#1c2b55','#293c6b','#3b5284','#587199']),GR=(['#1f4a35','#2a5e3e','#3b7446','#548c4c','#74a657','#9cc169'],['#081a30','#0c2139','#112a43','#173550','#20435f','#2f586f']))
# peaks: x, depth, height, width, depth-width, sharpness, ribs   low: green hills   sn: snow line   hz: haze
R={
 'seattle':dict(cam=.12,hz=80,pk=[(.02,2.0,.80,1.62,1.0,1.02,17)],env=.10,low=[(-1.5,1.35,.17,1.0),(1.5,1.35,.17,1.0),(-.5,1.2,.09,.8),(.7,1.15,.09,.8),(-2.4,1.1,.2,.9),(2.4,1.1,.2,.9)],sn=.33,band=.10,haze=.30,hc=('#c4dcee','#2a4a80'),L=(-.86,.46,.22),n=260000),
 'denver':dict(cam=.12,hz=80,pk=[(-.16,2.0,.70,1.0,.56,1.0,11),(.50,2.05,.62,.9,.5,1.0,10),(-.84,2.05,.66,1.0,.54,1.0,11),(1.16,2.0,.66,1.0,.54,1.0,10),(-1.55,1.95,.58,1.0,.54,1.0,10),(1.9,1.9,.60,1.0,.54,1.0,10),(-2.4,1.9,.6,1,.5,1,9),(2.7,1.9,.6,1,.5,1,9)],env=.46,low=[(-1.1,1.2,.25,.9),(.1,1.24,.21,.9),(1.2,1.2,.26,.9),(-2.2,1.1,.3,.9),(2.2,1.1,.3,.9)],sn=.30,band=.06,haze=.24,hc=('#bcd4ec','#5a4488'),L=(-.88,.42,.18),n=300000,warm=1),
 'saltlake':dict(cam=.10,hz=80,pk=[(.10,1.62,.66,.80,.46,.92,12),(-.40,1.66,.58,.7,.44,.92,11),(.58,1.60,.63,.76,.44,.92,11),(-.92,1.6,.65,.84,.46,.92,12),(1.12,1.56,.60,.8,.44,.92,11),(1.70,1.5,.60,.84,.44,.92,11),(-1.5,1.5,.56,.84,.44,.92,11),(-2.2,1.5,.6,.8,.4,.92,9),(2.3,1.5,.6,.8,.4,.92,9)],env=.44,low=[(-1.0,.98,.18,.7),(0,1.0,.13,.7),(1.0,.98,.18,.7),(-1.9,.95,.22,.7),(1.9,.95,.22,.7)],sn=.21,band=.07,haze=.16,hc=('#c0d6ee','#6a4694'),L=(-.90,.40,.14),n=320000,warm=1),
 'losangeles':dict(cam=.12,hz=80,pk=[(-.7,2.1,.52,.9,.5,1.2,8),(.4,2.2,.60,1.0,.5,1.2,9),(1.4,2.1,.55,.9,.5,1.2,8),(-1.7,2.0,.55,.9,.5,1.2,8),(2.4,1.9,.55,.9,.5,1.2,8)],env=.22,low=[(-1.35,1.0,.40,.62),(-.65,1.04,.37,.60),(.0,1.08,.40,.62),(.62,1.05,.36,.55),(1.25,1.0,.42,.62),(-2.0,.95,.42,.7),(2.0,.95,.42,.7)],sn=9,band=.1,haze=.40,hc=('#f2c6a4','#5c3a78'),L=(-.80,.50,.30),n=300000,GR=(['#4f5a3e','#66704a','#848658','#a59a66','#c7b27a','#e4cb92'],['#1a1838','#231f45','#2f2852','#3d3360','#51426e','#6b557c']),brush=1),
 'sanfrancisco':dict(cam=.10,hz=80,pk=[],env=0,low=[(-1.5,1.6,.42,.8),(-.8,1.75,.34,.6),(.0,1.9,.24,.7),(1.0,1.8,.24,.8),(1.9,1.6,.28,.8),(-2.3,1.4,.45,.8)],sn=9,band=.1,haze=.30,hc=('#c6dced','#3a3f7a'),L=(-.80,.50,.30),n=260000,GR=(['#3f5a45','#527050','#6d8a5a','#8fa066','#b3b678','#d0cb92'],['#101a38','#162345','#1f2e52','#2b3c60','#3c4f70','#546783'])),
}
def make(nm,nights):
    q_=R[nm]; ce=.0016; N,M=4600,1700; x,z=grid(N,M,ce); cam,hz=q_['cam'],q_['hz']; n1=fbm(x.shape,170,3,5); n2=fbm(x.shape,36,8,4); wx=x+.22*(fbm(x.shape,300,91,4)-.5); wz=z+.2*(fbm(x.shape,300,92,4)-.5); R1=fbm(x.shape,280,33,6,True); h=.015+.02*n1
    if q_['env']: e_=np.exp(-((wz-2.0)/.36)**2); h=np.maximum(h,q_['env']*e_*(.45+1.0*R1))
    for k,(bx,bz,bh,rx,rz,p,rb) in enumerate(q_['pk']):
        w_=np.clip(np.hypot((wx-bx)/rx,(wz-bz)/rz),0,1); g2=polar(wx,wz,bx,bz,31+k*7,rb,6); h=np.maximum(h,bh*(1-w_)**p*(1-.60*np.clip(w_*3,0,1)*(g2-.42))+(q_['env']*.30*R1)*(w_<1))
        if nm=='seattle': c_=np.clip(np.hypot((x-bx)/.16,(z-bz)/.16),0,1); h=np.where((w_<1),np.minimum(h,bh*.905+.05*(1-c_**2)+.02*(n1-.5)),h)   # the broad, rounded summit
    for bx,bz,bh,bw in q_['low']: h=np.maximum(h,bh*np.exp(-(((wx-bx)/bw)**2+((z-bz)/.24)**2)*2)*(.66+.66*n1+.18*(R1-.4)))
    h=erode(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.0),np.clip((h-.05)*6,0,1)*.7,q_['n'])
    for night in nights:
        i=int(night); L=q_['L']; a=run(h,ce,0,cam,hz,(L[0],L[1],-L[2])); m=a[...,0]>0; l,k=lam(a,L,.78); s_=a[...,6]; zz=a[...,2]; hh=a[...,1]; n=noise((H,W),8,1)*.5+noise((H,W),28,2)*.5; l=cv2.bilateralFilter(l.astype(np.float32),9,.2,5); t=np.clip((l*1.08-.02)*(.40+.60*s_)-np.clip(a[...,5]*.10,-.08,.08)+.06*(n-.5),0,1)
        GR=q_.get('GR',AL['GR'])[i]; sn=q_['sn']; sl=np.clip((hh-sn+q_['band']*(n-.5)*1.6)/.05,0,1)*np.clip((k-.40+.24*(n-.5)+.25*np.clip((hh-sn)*2,0,1))/.05,0,1); gl=np.clip((sn-.09-hh+.10*(n-.5))/.03,0,1) if sn<5 else np.ones_like(hh); c=mixc(ramp(t,AL['RK'][i]),ramp(t,AL['SN'][i]),sl); c=mixc(c,ramp(np.clip(t+.05,0,1),GR),gl)
        if q_.get('warm') and night: c=mixc(c,hx('#ff8f8a'),np.clip((l-.28)*1.7,0,1)*np.clip((hh-.24)*2.4,0,1)*(.30+.45*sl))   # last light on the peaks
        hc=hx(q_['hc'][i]); hk=np.clip((zz-.8)*q_['haze'],0,.55)+np.clip((.20-hh)*1.5,0,.34)*np.clip((zz-.7)*2,0,1); c=mixc(c,hc,np.clip(hk,0,.8)); al=m.astype(np.float32)
        PAL=(['#17402a','#1c4a2f','#1f4f38'],['#2c6a3c','#357741','#2f7046'],['#5f9a4a','#74ab52','#549150']) if not night else (['#050f20','#071529','#081a30'],['#0e2440','#12304a','#122c48'],['#23485f','#2f5a70','#1f4058'])
        if q_.get('brush'): PAL=(['#3f4a34','#4a5438','#39452f'],['#5d6a42','#6a7448','#56633c'],['#8a8c56','#97965e','#7c824e']) if not night else (['#121230','#17153a','#1a173c'],['#231f48','#2a2450','#262249'],['#403660','#4a3e68','#3a3158'])
        pr=gl*(noise((H,W),60,51,20)*.7+noise((H,W),20,52)*.3>(.46 if not q_.get('brush') else .56))*np.clip(1.5-zz*.5,0,1)*m; c,al=trees(c,al,a,PAL,lambda z_,h_:(hc,min(.75,float(np.clip((z_-.8)*q_['haze'],0,.5)+max(0,.20-h_)*1.4))),70000,15,pr*.85,6,'pine' if not q_.get('brush') else 'round',-1,.62+.6*cv2.GaussianBlur(t.astype(np.float32),(0,0),3)); yield night,save(nm,night,c,al,'#6fb0e4' if not night else '#101c4a')
if __name__=='__main__':
    for nm in sys.argv[1:]:
        for night,p in make(nm,[0,1]): cv2.imwrite(f'/tmp/T-{nm}-{night}.png',p[...,::-1])
