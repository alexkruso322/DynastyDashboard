# The sixteen cities. Run by draw6.py, which supplies the pieces.
WALLM={}
def cloud(*a): return  # the page draws its own clouds for the weather
def cloud_drawn(x,y,s,A='#ffffff',B='#dbe7f2'):   # a heaped summer cloud with a flat base
    L=[(-17,-2,5),(-11,-5.6,6.6),(-3,-9.6,8.4),(6,-7.4,7.6),(13,-4,6),(18,-1.8,4.4)]; c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-30,-30,60,31.4); c.clip()
    for dx,dy,co in((0,0,B),(-.9,-1.5,A)): [dot(a_+dx,b_+dy,r_*(1 if dy==0 else .86),rgb(co)) for a_,b_,r_ in L]; c.rectangle(-19,-4,38,5.4) if dy==0 else c.rectangle(-15,-6,28,3); fill(rgb(co))
    c.restore()
CG=['#9fb4c6','#b4c4d0','#8ba6bc','#c2ccd2','#a8b8b8','#7f9cb4'] if DAY else ['#26315f','#2c3868','#222c58','#313d70','#283462','#1f2a54']      # cool glass
CB=['#c9b49a','#b89a80','#d8c8b0','#a88a74','#c2a68c'] if DAY else ['#3a3058','#443454','#352c56','#4c3a56','#403256']   # stone and brick
# Flat drawn mountains: a ridgeline, a snowline, and one soft shaded side to every peak, in quiet colors so the city in front stays easy to read
def ridge(pts,snow,cols,base=92,seed=1,rough=1.0,tong=(1.5,5),shade=.55,spurs=2,lean=.55,conc=1.35):
    q=random.Random(seed); R1,R2,S1,SH=cols; X=np.arange(pts[0][0],pts[-1][0]+.1,1.0); Y=np.zeros(len(X))
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):   # each slope is steeper near its peak, as real ones are
        m=(X>=x0)&(X<=x1); t=(X[m]-x0)/(x1-x0); Y[m]=y0+(y1-y0)*(t**conc if y1<y0 else 1-(1-t)**conc)
    ym=float(np.mean(Y))
    for st,am in((9,1.5),(4,.8),(2,.35)): k_=np.arange(X[0]-st,X[-1]+2*st,st); Y=Y+np.interp(X,k_,[q.uniform(-am,am)*rough for _ in k_])
    sky=list(zip(X,Y)); yat=lambda x:float(np.interp(x,X,Y)); c.save(); path(*([(X[0],base)]+sky+[(X[-1],base)])); c.clip()
    top_=min(Y); c.rectangle(X[0],top_-2,X[-1]-X[0],base-top_+2); fill(lg(0,top_,0,base-6,(0,R1,1),(1,R2,1)))
    # the snow, reaching lower down the gullies than on the ribs between them
    p=[]; x=X[0]; up=False
    while x<X[-1]+6: ys=snow+.45*(yat(x)-ym)+((q.uniform(*tong) if q.random()<.62 else q.uniform(0,tong[0])) if up else -q.uniform(0,tong[1]*.7)); p.append((x,ys)); x+=q.choice([1.4,2.2,3.4,5,7])*q.uniform(.8,1.2); up=not up
    poly([(X[0],0)]+p+[(X[-1],0)],S1)
    # the shaded side of each peak and of the smaller spurs that run down from the ridge
    pk=[k for k in range(4,len(X)-4) if Y[k]==min(Y[max(0,k-7):k+8])]
    for n,k in enumerate(pk):
        x0,y0=X[k],Y[k]; nx=X[pk[n+1]] if n+1<len(pk) else X[-1]+10; seg=range(k,min(len(X),int(nx-X[0])+1)); v=max(seg,key=lambda t:Y[t]) if len(seg)>1 else k
        sp=[(x0,y0)]; x=x0; y=y0
        while y<base: y+=q.uniform(3,5.5); x+=q.uniform(-1.6,2.6)*lean*1.6; sp.append((x,y))
        poly(sp+[(X[v]+(base-Y[v])*.42,base),(X[v]+1.5,Y[v]+5)]+[(X[t],Y[t]-.6) for t in range(v,k,-1)],SH,shade)
        for _ in range(spurs):   # little ribs on the lit side
            a_=x0-q.uniform(3,15); 
            if a_<X[0]+2: continue
            b_=yat(a_)+q.uniform(.5,3); h_=q.uniform(5,12); w_=q.uniform(1.4,3.2); poly([(a_,b_),(a_+w_*.5,b_+h_*.45),(a_+w_*1.6,b_+h_),(a_-w_*.15,b_+h_*.8)],SH,shade*.62)
    c.restore()
def closer(k,x0=544,x1=None):   # stand nearer to the city: everything drawn next is k times larger, measured from the ground up
    c.save(); c.rectangle(284,-2,520,HB+6); c.clip(); c.translate(x1 or x0,HB); c.scale(k,k); c.translate(-x0,-HB)
def mist(y0,y1,a):   # a pale haze at the foot of the mountains, so the city stands out in front of it
    g_=C.LinearGradient(0,y0,0,y1); q_=P2('#38396e','#e4eef5'); g_.add_color_stop_rgba(0,*q_,0); g_.add_color_stop_rgba(1,*q_,a); c.rectangle(280,y0,530,HB+2-y0); c.set_source(g_); c.fill()
def hills(y,amp,col,seed=1,base=92,f=1.0):   # long smooth foothills
    q=random.Random(seed); a_=[(q.uniform(.018,.03)*f,q.uniform(0,6),1),(q.uniform(.045,.07)*f,q.uniform(0,6),.45),(q.uniform(.11,.16)*f,q.uniform(0,6),.16)]
    poly([(280,base)]+[(x,y-amp*sum(w*math.sin(x*k+p) for k,p,w in a_)) for x in np.arange(280,811,2)]+[(810,base)],col)
if KIND=='seattle':
    setz((.80,.89,.95),(.14,.28,.42)); skyglow((.1,.4,.5),(.30,.62,.66),.34); hills(65,2.4,P2('#24446a','#aec7d8'),seed=4)
    ridge([(334,78),(360,72),(386,63.5),(404,56),(420,47),(434,38.5),(444,32.6),(450,30.4),(455,31),(464,28),(472,28.4),(478,31),(488,37),(500,44.5),(510,49.5),(517,50),(530,57.5),(552,67),(584,77)],56,[P2('#3a5784','#a3bacf'),P2('#294768','#b4cad8'),P2('#93a9d0','#f5f9fc'),P2('#2f4a7c','#7f9cbc')],seed=11,rough=.45,tong=(3,10),shade=.42,spurs=0,conc=1.0,lean=.9)
    for x_,y_,h_,w_,d_ in((430,55,11,2.2,-5),(446,48,16,2.6,-4),(459,52,14,2,-1),(476,45,15,2.6,4),(492,52,12,2.2,5),(506,57,9,1.8,5),(416,60,8,1.8,-4)): poly([(x_,y_),(x_+d_*.5+w_*.6,y_+h_*.5),(x_+d_+w_,y_+h_),(x_+d_-w_*.6,y_+h_)],P2('#35507e','#9ab3c9'),.9)   # dark ribs of rock between the glaciers
    hills(70.5,2.0,P2('#1d3d52','#90b2b6'),seed=9)
    rows(3,CG+CB[:2],[(5,11,6,11,.42)]); hf=lambda x:.6+1.1*math.exp(-((x-668)/62)**2)+.35*math.exp(-((x-390)/46)**2); rows(8,CG,[(9,19,7,12,.22)],hf=hf)
    # the tall group downtown: the black tower, the stepped white one, the domed one, the slanted glass
    bld(690,13,56,P2('#1a2140','#3f4c5a'),'step',.06,'glass',5,p=.6); bld(668,12,42,P2('#36427a','#9fc0d4'),'round',.08,'glass',6); bld(650,11,37,P2('#4a4468','#d6cdbc'),'pyr',.10,'grid',7); bld(706,11,45,P2('#2f3f74','#8fb4cc'),'slant',.08,'glass',8); bld(722,12,38,P2('#3f3a62','#cbbba4'),'crown',.10,'vert',9); bld(738,11,31,P2('#2a3a6c','#a9c4d2'),'slantr',.10,'glass',10); bld(634,10,30,P2('#33406e','#b6c8d2'),'',.12,'glass',11); bld(756,12,25,P2('#433a5e','#c0a68c'),'step',.12,'grid',12)
    bld(372,11,25,P2('#2c3a68','#a4bccb'),'crown',.12,'glass',13); bld(386,12,30,P2('#38406e','#c8d0d2'),'',.10,'grid',14); bld(402,10,23,P2('#443a5e','#bfa48c'),'step',.12,'grid',15); bld(322,12,18,P2('#443a5e','#b8957c'),'',.14,'grid',16); bld(340,10,21,P2('#2c3a68','#9db8c8'),'slant',.14,'glass',17)
    treeline(HB-1.2,2.3,seed=5); pines(HB+1,286,330,5,10); pines(HB+1,776,806,5,11); pines(HB+1,436,476,6,8); pines(HB+1,574,612,6,8)
    # the Needle
    x=604; b=HB+1; y=b-71; N1,N2,N3,OR=P2('#eaf4ff','#ffffff'),P2('#a4b6d8','#d6dbdf'),P2('#4c5f92','#8f9aa6'),P2('#ffb45a','#e88a3a'); (not DAY) and rgl(x,y+15,34,(.7,.95,1),.55)
    leg=lambda u:1.5+5.6*abs(1.6*(u-.42))**1.7 if u<.42 else 1.5+1.9*((u-.42)/.58)**2.2   # u: 0 at the ground, 1 at the saucer
    H_=54
    for s_ in(-1,1): poly([(x+s_*leg(u),b-H_*u) for u in np.linspace(0,1,40)]+[(x+s_*max(0,leg(u)-(1.5-.4*u)),b-H_*u) for u in np.linspace(1,0,40)],N1 if s_<0 else N2)
    rect(x-.9,b-H_,1.8,H_,N2); rect(x+.3,b-H_,.6,H_,N3); [line([(x-leg(u),b-H_*u),(x+leg(u),b-H_*u)],.45,N2) for u in(.12,.24,.34,.5,.62,.74,.85)]; rect(x-6,b-H_*.30,12,1.8,N1); rect(x-6,b-H_*.30+1.3,12,.6,N3)
    sy=b-H_; path((x-3,sy+.4),(x-6,sy-1.6,x-9,sy-2.4,x-12.6,sy-3.4),(x+12.6,sy-3.4),(x+9,sy-2.4,x+6,sy-1.6,x+3,sy+.4)); fill(lg(x-12,0,x+12,0,(0,N2,1),(.35,N1,1),(1,N3,1))); [line([(x+d*.28,sy),(x+d,sy-3.2)],.25,N3,.7) for d in np.arange(-11,12,2.2)]
    rect(x-13.6,sy-4.6,27.2,1.3,N1); rect(x-13.6,sy-3.5,27.2,.4,N3); rect(x-10,sy-7,20,2.5,(1,.90,.62) if not DAY else rgb('#4f7186')); [rect(x-10+k*2,sy-7,.4,2.5,N1) for k in range(11)]; path((x-13,sy-7),(x-9,sy-8.6,x-5,sy-9.8,x-3,sy-11.4),(x+3,sy-11.4),(x+5,sy-9.8,x+9,sy-8.6,x+13,sy-7)); fill(lg(x-13,0,x+13,0,(0,N2,1),(.35,N1,1),(1,N3,1))); rect(x-13.4,sy-7.3,26.8,.8,OR if DAY else N1); rect(x-2.6,sy-12.6,5.2,1.3,N1); poly([(x-1.7,sy-12.6),(x+1.7,sy-12.6),(x+.5,sy-17),(x-.5,sy-17)],N2); line([(x,sy-17),(x,sy-23.6)],.5,N1); (not DAY) and (dot(x,sy-23.6,.7,(1,.4,.35)),rgl(x,sy-23.6,5,(1,.4,.35),.8),[dot(x+d,sy-4,.42,(1,.95,.75)) for d in np.arange(-13,13.5,1.7)])
    # the bay, a ferry, sails
    water(HB+1.4,92,((0,'#1c4a62','#7fc0d6'),(.5,'#12344e','#4a97b8'),(1,'#0a2238','#3a86aa')),g=(('#2f6a80','#0a1c30','#5aa0a8'),('#d6f0f4','#2f7396','#ffffff','#5aa8c4')))
    if not DAY: shimmer([(x_,co) for x_,co in [(604,(.8,.95,1)),(600,(.8,.95,1)),(608,(.8,.95,1)),(690,(1,.88,.6)),(668,(1,.88,.6)),(706,(1,.88,.6)),(386,(1,.88,.6))]*2+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(46)]],HB+2.6)
    def ferry(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); GR_=P2('#2f8a6c','#1f7a58'); path((-21,-3.4),(21,-3.4),(19.4,0),(-19.4,0)); fill(P2('#dfe6f6','#ffffff')); rect(-20.4,-2.3,40.8,.9,GR_); rect(-18,-7,36,3.7,P2('#c6d0ea','#ffffff')); [rect(-16.6+k*2.6,-6.2,1.7,1.6,(1,.88,.55) if not DAY else rgb('#4a6a80')) for k in range(13)]; rect(-14,-9.8,28,2.9,P2('#c6d0ea','#ffffff')); [rect(-12.8+k*2.5,-9.1,1.5,1.2,(1,.88,.55) if not DAY else rgb('#4a6a80')) for k in range(11)]; rect(-14,-10.3,28,.6,GR_); [rect(d-2,-12.8,4,2.6,P2('#c6d0ea','#ffffff')) or rect(d-1.6,-12.2,3.2,1,(1,.88,.55) if not DAY else rgb('#3a566a')) for d in(-10,10)]; rect(-1.7,-14.4,3.4,4.3,P2('#dfe6f6','#ffffff')); rect(-1.7,-14.4,3.4,1.4,GR_); c.restore()
    ferry(446,90.4,.86); ferry(548,87,.44); sailb(372,89.6,.6); sailb(578,89.6,.52,-1); sailb(744,89.4,.66); sailb(330,87.6,.42,-1)
    P=[P2(a,b) for a,b in(('#9fc4c0','#d2ddd4'),('#33525c','#5f7d72'),('#1c343e','#3c5850'),('#0c1c26','#22372f'),('#2f5a50','#3f7a5c'))]; TB,TB2=P2('#5a4238','#8a6040'),P2('#33262a','#5f4028')
    def orn(x,t): [poly([(x+d-z*.34,t-.4),(x+d,t-z),(x+d+z*.34,t-.4)],P2('#1c4a40','#2f6b48')) or poly([(x+d-z*.34,t-.4),(x+d,t-z),(x+d,t-.4)],P2('#2a6050','#4a8a5c')) for d,z in((0,6),(4.4,4.4),(-4.4,4.8),(8.5,5.6))]
    def draw(l,h,m,t,b,s):
        for x_ in(l+2.6,m,h-2.6): rect(x_-1.9,t-6,3.8,b-t+6,TB); rect(x_-1.9,t-6,1.1,b-t+6,hz3(TB,WHT,.2)); rect(x_+1,t-6,.9,b-t+6,TB2)
        for y0 in(t,t+20,t+40,t+60): rect(l-1.6,y0,h-l+3.2,2.4,TB); rect(l-1.6,y0,h-l+3.2,.6,hz3(TB,WHT,.25)); 
        for y0 in(t+2.4,t+22.4,t+42.4): line([(l+2.6,y0+17.4),(m,y0)],1.1,P[0]); line([(h-2.6,y0+17.4),(m,y0)],1.1,P[0]); [ (rect(m+d-4,y0+7.6,8,9.6,(1,.80,.46) if not DAY else rgb('#6d8c90')),line([(m+d,y0+7.6),(m+d,y0+17)],.5,TB2)) for d in(-7.9,7.9)]; (not DAY) and rgl(m,y0+11,15,(1,.72,.38),.42)
        poly([(l-4,t-3.6),(m,t-14),(h+4,t-3.6),(h+4,t-1),(m,t-11.2),(l-4,t-1)],TB); line([(l-4,t-3.8),(m,t-14.2),(h+4,t-3.8)],.9,P2('#3f7a64','#4f8a5c')); poly([(l,t),(m,t-11),(h,t)],P2('#2a4a4c','#5a7a70')); star(m,t-4.4,2.4,P[0])
        [poly([(x_-3.6+k*.6,b+1-k*3.6),(x_,b-7-k*3.6),(x_+3.6-k*.6,b+1-k*3.6)],P2('#174036','#2f6b48')) for x_ in(l-1,h+1) for k in range(4)]
    stands(facade(P,'truss','slope',orn=orn),gate(P,24,draw),suites(P,lambda x,y:(poly([(x-2.4,y+2.6),(x,y-2.8),(x+2.4,y+2.6)],P2('#4f9c84','#e6efe6')))),P2('#0f1c26','#3a4a48'),rims(P),bh=12)
elif KIND=='nashville':
    setz((.96,.88,.76),(.36,.18,.42)); skyglow((.6,.2,.6),(1,.45,.45),.55); PKN,BLN,AMN,GRN,VIN=[k if not DAY else hz3(k,rgb('#8a5a4a'),.12) for k in((1,.28,.58),(.25,.80,1),(1,.72,.25),(.45,1,.62),(.72,.45,1))]
    treeline(HB-6,3.4,seed=2,cols=[P2('#231a40','#7f9a5c'),P2('#2a1f48','#93a866')]); rows(4,CG+CB,[(6,14,7,12,.45)]); rows(11,CG+CB,[(12,24,8,13,.24)],hf=lambda x:.7+.7*math.exp(-((x-560)/110)**2))
    # the twin-spired tower and the ones round it
    x=566; w=19; bld(x,w,45,P2('#33386e','#8fb0c4'),'',.03,'glass',3,p=.7); y=HB-45; D1,D2=P2('#5a64a8','#cfe2ec'),P2('#262c60','#6f90a6')
    for s_ in(-1,1): path((x+s_*w*.5,y+.5),(x+s_*w*.5,y-7,x+s_*w*.46,y-10,x+s_*w*.36,y-13),(x+s_*w*.30,y-8,x+s_*w*.18,y-3.6,x,y-2.4),(x,y+.5)); fill(D1 if s_<0 else D2); line([(x+s_*w*.37,y-11),(x+s_*w*.37,y-24)],.7,D1); line([(x+s_*w*.37,y-20),(x+s_*w*.37,y-27)],.35,D1); (not DAY) and (dot(x+s_*w*.37,y-27,.6,(1,.35,.4)),rgl(x+s_*w*.37,y-26,5,(1,.4,.5),.8))
    (not DAY) and rgl(x,y-4,20,(.6,.7,1),.5); bld(540,13,37,P2('#443460','#d0b898'),'crown',.08,'vert',6); bld(592,13,40,P2('#2c3a70','#a8c2ce'),'slant',.08,'glass',7); bld(610,12,31,P2('#4a3458','#c49a78'),'step',.10,'grid',8); bld(516,13,31,P2('#2c3a70','#9ab6c6'),'round',.10,'glass',9); bld(626,12,35,P2('#36407a','#b8ccd2'),'slantr',.10,'glass',10); bld(500,12,24,P2('#4a3458','#cfa988'),'',.12,'grid',12); bld(688,13,29,P2('#2c3a70','#a2bccb'),'notch',.12,'glass',13); bld(450,13,27,P2('#4a3a62','#c8b498'),'step',.12,'grid',14); bld(740,12,22,P2('#4a3458','#c09478'),'',.14,'grid',15); bld(400,12,23,P2('#2c3a70','#9db8c6'),'crown',.14,'glass',16)
    # Broadway: old brick fronts under their signs
    BRK=[('#6a2f3a','#a85040'),('#54323e','#8a4a3a'),('#7a4236','#c0704a'),('#4a3a4c','#7a6a5c'),('#643040','#b45a48')]; q=random.Random(5); x=292; n=0; SG=['HONKY TONK','MUSIC','BOOTS','LIVE','GUITARS','SALOON','DANCE','B-B-Q','RECORDS','STAGE']; FR=[]
    while x<796:
        w=q.uniform(17,23); h=q.uniform(17,24); a,b_=BRK[n%5]; co=P2(a,b_); y=HB+4-h; rect(x,y,w,h,co); bricks(x,x+w,y,HB+4,tuple(v*.7 for v in co),1.5,3.4,.5); rect(x+w-1.6,y,1.6,h,(0,0,0),.22); rect(x-.4,y-1.6,w+.8,2,hz3(co,WHT,.42)); rect(x-.4,y+.4,w+.8,.4,(0,0,0),.4); n%2 and path((x+w*.3,y-1.4),(x+w*.35,y-4.6,x+w*.65,y-4.6,x+w*.7,y-1.4)) or None; n%2 and fill(hz3(co,WHT,.42))
        k_=int(w//5); [ (archp(x+w*(i+.5)/k_,1.35,y+2.6,y+8.2),fill(hz3(co,WHT,.45)),archp(x+w*(i+.5)/k_,.95,y+3.1,y+7.9),fill((1,.82,.5) if not DAY else rgb('#4f5f70'))) for i in range(k_)]; rect(x+1,HB-3.6,w-2,7,(1,.70,.36) if not DAY else rgb('#5a4038')); [rect(x+1+(w-2)*i/5,HB-3.6,.5,7,tuple(v*.6 for v in co)) for i in range(6)]; (not DAY) and rgl(x+w/2,HB-1,w*.8,(1,.6,.3),.45); FR.append((x,w,y)); x+=w; n+=1
    NC=[PKN,BLN,AMN,GRN,VIN]
    for i,(x,w,y) in enumerate(FR):   # a painted board over each door
        cN=NC[i%5]; rect(x+1,HB-7.4,w-2,3.7,P2('#1c0f28','#3a2430')); neon([(x+1,HB-7.4),(x+w-1,HB-7.4),(x+w-1,HB-3.7),(x+1,HB-3.7)],.42,cN,True); t_=SG[i%10]; txt(t_,x+w/2,HB-4.5,min(3.1,(w-3)/len(t_)*1.5),(1,.97,.9) if not DAY else rgb('#fff0d8'))
    def blade(x,y,h,t_,cN,cN2):   # a tall sign standing off a wall, one letter under another
        rect(x-2.6,y,5.2,h,P2('#2a1238','#4a2434')); neon([(x-2.6,y),(x+2.6,y),(x+2.6,y+h),(x-2.6,y+h)],.55,cN,True); s_=(h-3)/len(t_); [txt(ch,x,y+2+s_*(k+.82),min(4,s_*1.12),(1,.98,.9) if not DAY else rgb('#ffe9c4')) for k,ch in enumerate(t_)]; star(x,y-3,3,cN2); (not DAY) and rgl(x,y+h/2,h*.6,cN,.42)
    blade(498,33,34,'MUSIC',PKN,AMN); blade(634,36,32,'SONGS',BLN,PKN); blade(420,42,27,'HONKY',AMN,BLN); blade(706,42,27,'DANCE',VIN,AMN); blade(350,48,22,'LIVE',GRN,PKN); blade(764,48,22,'BOOTS',PKN,GRN)
    def guitar(x,y,s,an,cN):   # the big guitar on the roof
        c.save(); c.translate(x,y); c.rotate(an); c.scale(s,s); (not DAY) and rgl(0,-6,34,cN,.55); body=[(0,-1),(-5.6,-1.6,-7.4,4,-4.6,7.4),(-8.6,10,-9.6,19,0,19.4),(9.6,19,8.6,10,4.6,7.4),(7.4,4,5.6,-1.6,0,-1)]; path(*body); fill(P2('#e07a30','#d8803a')); c.move_to(*body[0]); [c.curve_to(*k) for k in body[1:]]; c.set_line_width(1.1); c.set_source_rgb(*(cN if not DAY else rgb('#5a2c1c'))); c.stroke(); dot(0,6.6,2.3,P2('#2a1024','#3a1c14')); rect(-2.8,13.6,5.6,1.2,P2('#2a1024','#3a1c14')); rect(-1.1,-22,2.2,27,P2('#5a2c38','#6a3a24')); [rect(-1.1,-21+k*2.4,2.2,.35,P2('#ffe0a0','#e8d0a0')) for k in range(9)]; poly([(-1.8,-22),(-2.4,-28.4),(2.4,-28.4),(1.8,-22)],P2('#e07a30','#8a4a28')); [dot(d,-27+k*2,.6,P2('#ffe0a0','#f4e6c0')) for d in(-2.6,2.6) for k in range(3)]; [line([(d,-22),(d,14)],.18,P2('#ffeec8','#fff8e4')) for d in(-.6,-.2,.2,.6)]; c.restore()
    [line([(x_,60),(x_,HB-16)],1.1,P2('#6a5a90','#5f5a5c')) or line([(x_+.3,60),(x_+.3,HB-16)],.3,P2('#a898d0','#a8a4a2')) for x_ in(470,477,653,660)]; [line([(a_,57),(b_,66)],.6,P2('#6a5a90','#5f5a5c')) for a_,b_ in((470,477),(477,470),(653,660),(660,653))]; guitar(466,41,.92,-.42,PKN); guitar(664,43,.84,.42,BLN)
    # the river walk and the pedestrian bridge at the end of the street
    rect(280,HB+4,530,10,P2('#2a1c38','#8a7460')); water(HB+6,92,((0,'#3a2458','#9ab0a4'),(1,'#1a1238','#6f9090')),n=360,g=(('#6a3f78','#1a1030','#a05a80'),('#dfe8dc','#5a7a7a','#fffaf0'))); (not DAY) and shimmer([(r.uniform(290,800),r.choice([PKN,BLN,AMN,VIN])) for _ in range(90)],HB+6.6,6)
    BR_=P2('#8a94c8','#7a8a92'); [ (line([(x0+w*u,HB+5.4) for u in(0,1)],.9,BR_),line([(x0+w*u,HB+5.4-6.4*math.sin(math.pi*u)) for u in np.linspace(0,1,16)],.8,BR_),[line([(x0+w*u,HB+5.4),(x0+w*u,HB+5.4-6.4*math.sin(math.pi*u))],.4,BR_) for u in np.arange(.125,1,.125)]) for x0,w in((288,34),(322,34),(732,34),(766,34))]
    P=[P2(a,b) for a,b in(('#ffc890','#f0dcc0'),('#6a2f3a','#a85a44'),('#3f1c2c','#74382c'),('#200f20','#3f1f1c'))]; WD,WD2=P2('#7a3f2a','#8a4a28'),P2('#ffe0a0','#e8d0a0')
    def orn(x,t): neon([(x-3.4,t+1.1),(x+3.4,t+1.1)],.6,NC[int(x/17)%5])
    def draw(l,h,m,t,b,s):
        rect(l-1.4,t-1,h-l+2.8,2.6,P[0]); rect(l-1.4,56,h-l+2.8,1.6,P[0]); [ (archp(x_,2.6,y0,y0+11),fill(P[0]),archp(x_,1.9,y0+.9,y0+10.6),fill((1,.78,.44) if not DAY else rgb('#4f5f70')),(not DAY) and rgl(x_,y0+6,9,(1,.7,.35),.5)) for x_ in(l+5,h-5) for y0 in(t+6,t+22,62)]
        w=6.8; rect(m-w,t-12,2*w,b-t+4,P2('#2a1238','#4a2434')); path((m-w,t-12),(m-w,t-19,m+w,t-19,m+w,t-12)); fill(P2('#2a1238','#4a2434')); 
        rect(m-1.5,t-9,3,42,WD); [rect(m-1.5,t-8+k*3,3,.5,WD2) for k in range(14)]; poly([(m-2.4,t-9),(m-3,t-15.4),(m+3,t-15.4),(m+2.4,t-9)],P2('#e07a30','#c8703a')); [dot(m+d,t-14+k*2.2,.7,WD2) for d in(-3.4,3.4) for k in range(3)]; path((m,t+31),(m-5,t+31,m-6.2,t+36,m-4,t+39),(m-7.4,t+42,m-7.2,t+51,m,t+51.4),(m+7.2,t+51,m+7.4,t+42,m+4,t+39),(m+6.2,t+36,m+5,t+31,m,t+31)); fill(P2('#e07a30','#d8803a')); dot(m,t+38.6,2,P2('#2a1024','#3a1c14')); [line([(m+d,t-9),(m+d,t+46)],.2,WD2) for d in(-.7,0,.7)]
        for k in range(60): u=k/60; yy=t-12+u*(b-t-2); [ (dot(m+d,yy,.6,(1,.95,.78)),(not DAY) and k%2==0 and rgl(m+d,yy,3,(1,.75,.35),.6)) for d in(-w,w)]
        [ (dot(m-w*math.cos(a_),t-12-5.4*math.sin(a_),.7,(1,.95,.78)),(not DAY) and rgl(m-w*math.cos(a_),t-12-5.4*math.sin(a_),3,(1,.75,.35),.6)) for a_ in np.linspace(0,math.pi,11)]
    stands(facade(P,'arch','bulbs',brick=1,orn=orn),gate(P,24,draw,brick=1),suites(P,lambda x,y:(star(x,y,2.5,P2('#ffd27a','#f0c060'))),brick=True),P2('#200f20','#4a2a28'),rims(P,lambda x,y:(dot(x,y,.75,(1,.93,.7)),(not DAY) and rgl(x,y,3,(1,.75,.35),.5)),4.25),bh=8)
elif KIND=='boston':
    setz((.82,.88,.94),(.26,.26,.48)); skyglow((.3,.35,.75),(1,.62,.40),.42); BRK=['#a85a48','#b8685a','#94503e','#c08066'] if DAY else ['#54304a','#5e3850','#48294a','#6a4252']
    rows(6,CG+CB,[(5,13,6,11,.45)]); rows(9,CG+BRK,[(9,18,7,12,.24)],hf=lambda x:.8+.8*math.exp(-((x-590)/70)**2))
    # the skyline: the blue glass slab, the square one with the white crown, the rounded and the notched ones
    bld(662,15,55,P2('#31488c','#8fc0dc'),'',.06,'glass',4,p=.45); bld(690,15,50,P2('#474a78','#c2c6c4'),'crown',.08,'vert',5); bld(608,13,41,P2('#4a3f66','#d0b8a0'),'step',.08,'grid',6); bld(592,12,35,P2('#2f4078','#a8c4d2'),'round',.10,'glass',7); bld(624,12,45,P2('#36407a','#9db8ca'),'slant',.08,'glass',8); bld(640,11,34,P2('#5a3a50','#b87a66'),'pyr',.10,'grid',9); bld(708,12,33,P2('#2f4078','#b0c8d4'),'notch',.12,'glass',10); bld(724,12,26,P2('#5a3a50','#c08a74'),'step',.12,'grid',11); bld(500,12,29,P2('#36407a','#a4bccc'),'crown',.12,'glass',12); bld(484,12,24,P2('#5a3a50','#bf8a78'),'',.14,'grid',13); bld(760,12,20,P2('#3a3a68','#c8ccc8'),'',.14,'grid',14)
    # the State House on its hill
    path((364,HB),(384,HB-9,404,HB-11,420,HB-11),(436,HB-11,456,HB-8,478,HB)); fill(P2('#173a34','#5f9a50')); treeline(HB-6,2.2,368,474,3.2,seed=8); capitol(420,HB-9,.96,True,25,M=[P2(a,b) for a,b in(('#ffe8c8','#ffffff'),('#8a4a50','#b0604c'),('#4a2c44','#74402f'))])
    # the Custom House: granite temple below, slim tower and pointed clock top above
    x=547; b=HB+1; G1,G2,G3=[P2(a,b_) for a,b_ in(('#ffe6bc','#f6efe0'),('#c4a07e','#cfc4b0'),('#6a5068','#8f8674'))]; (not DAY) and rgl(x,30,40,(1,.85,.55),.6); rect(x-7,b-47,14,47,G2); rect(x+2.6,b-47,4.4,47,G3,.7); rect(x-7,b-47,1.6,47,G1)
    for k in range(5): [rect(x-5+k*2.3,yy,1.1,1.8,(1,.86,.55) if (not DAY and r.random()<.7) else P2('#4a3a5c','#6d7a84')) for yy in np.arange(b-41,b-14,3)]
    rect(x-8,b-48.4,16,1.8,G1); rect(x-5.8,b-57,11.6,9,G2); rect(x+2.2,b-57,3.6,9,G3,.6); rect(x-6.6,b-58,13.2,1.4,G1); clockf(x,b-52.4,3.5); poly([(x-6,b-58),(x-2,b-66),(x+2,b-66),(x+6,b-58)],P2('#6a5a78','#8a8f88')); poly([(x+1,b-58),(x+.6,b-66),(x+2,b-66),(x+6,b-58)],P2('#3c3458','#666c68')); [line([(x-5.4+k*.9,b-58.4-k*1.9),(x+5.4-k*.9,b-58.4-k*1.9)],.25,G3) for k in range(4)]; rect(x-1.8,b-68,3.6,2.2,G1); poly([(x-1.8,b-68),(x,b-72.4),(x+1.8,b-68)],P2('#ffd88a','#d8b048')); line([(x,b-72),(x,b-76)],.45,P2('#ffd88a','#d8b048')); (not DAY) and rgl(x,b-68,8,(1,.86,.5),.7)
    rect(x-13,b-12,26,12,G2); [shaft(x+d,1,b-11,b-1,G1,G2,G3) for d in(-10.6,-6.4,-2.1,2.1,6.4,10.6)]; rect(x-13.6,b-13,27.2,1.8,G1); poly([(x-14,b-13),(x,b-18),(x+14,b-13)],G2); line([(x-14,b-13),(x,b-18),(x+14,b-13)],.6,G1); rect(x-14,b-1,28,1.4,G1)
    # brick rowhouses along the water, black shutters, white trim
    q=random.Random(9); 
    def rowh(x0,x1):
        x=x0; n=0
        while x<x1-6:
            w=q.uniform(8.6,11); h=q.uniform(13,17); co=rgb(q.choice(BRK)); y=HB+1.6-h; rect(x,y,w,h,co); bricks(x,x+w,y,HB+1.6,tuple(v*.72 for v in co),1.1,2.6,.45); poly([(x-.4,y),(x+w*.16,y-3.2),(x+w*.84,y-3.2),(x+w+.4,y)],P2('#2a2a4c','#5a626c')); [poly([(x+w*u-1.2,y-.2),(x+w*u,y-3),(x+w*u+1.2,y-.2)],hz3(co,WHT,.6)) for u in(.32,.68)]; rect(x-.3,y-.2,w+.6,.8,P2('#c8b0b0','#f4eee2')); [rect(x+w*u,y-5.6,1.4,3.4,tuple(v*.8 for v in co)) for u in(.04,.84)]
            for yy in(y+1.8,y+6.2): [ (rect(x+w*u-1.5,yy,3,2.9,P2('#14142a','#20262c')),rect(x+w*u-.8,yy,1.6,2.9,(1,.84,.52) if not DAY and q.random()<.75 else P2('#3a3454','#8fa4b0')),rect(x+w*u-.8,yy+1.3,1.6,.3,P2('#c8b0b0','#f4eee2'))) for u in(.24,.74)]
            rect(x+w*.5-1.1,HB-2.6,2.2,4.2,P2('#c8b0b0','#f4eee2')); rect(x+w*.5-.7,HB-2.1,1.4,3.7,P2(*q.choice([('#7a2430','#a02a2a'),('#1c3a5c','#2c5a7c'),('#1c4a3c','#2f6b4c')]))); x+=w; n+=1
    rowh(290,374); rowh(470,532); rowh(562,650)
    # the white cable bridge over the river mouth
    TW=(706,756); yd=HB-1; WC=P2('#dfe8ff','#ffffff'); WC2=P2('#8f9cd0','#c4ccd2'); (not DAY) and [rgl(t_,yd-22,26,(.45,.6,1),.55) for t_ in TW]
    for t_ in TW:
        for s_ in(-1,1): [line([(t_,yd-34+k*1.5),(t_+s_*(4+k*2.6),yd)],.26,WC,.9) for k in range(9)]
        poly([(t_-5.6,HB+6),(t_-1,yd-32),(t_-1,yd-42),(t_+1,yd-42),(t_+1,yd-32),(t_+5.6,HB+6),(t_+3.4,HB+6),(t_,yd-24),(t_-3.4,HB+6)],WC); poly([(t_+.2,yd-42),(t_+1,yd-42),(t_+1,yd-32),(t_+5.6,HB+6),(t_+4.4,HB+6),(t_+.2,yd-30)],WC2); poly([(t_-1,yd-42),(t_,yd-45),(t_+1,yd-42)],WC)
    rect(662,yd,146,1.9,WC2); rect(662,yd,146,.6,WC); (not DAY) and glowdots([(x_,yd-.6) for x_ in np.arange(666,806,7)],3,.6)
    water(HB+1.6,92,((0,'#26356c','#7fb4d8'),(.5,'#18244f','#4a8abb'),(1,'#101a3c','#5f9cc6'))); rect(280,HB+1.2,530,1,P2('#6a5a70','#cbbfa8'))
    if not DAY: shimmer([(x_,co) for x_,co in [(547,(1,.88,.58)),(544,(1,.88,.58)),(550,(1,.88,.58)),(420,(1,.88,.58)),(706,(.7,.8,1)),(756,(.7,.8,1)),(662,(1,.88,.6))]*2+[(r.uniform(290,800),r.choice(LAMP)) for _ in range(50)]],HB+2.6)
    [sailb(x_,y_,s_,m_) for x_,y_,s_,m_ in((340,89.8,.62,1),(456,89.4,.5,-1),(500,90.4,.72,1),(600,90,.6,-1),(640,88,.42,1),(730,90,.56,1),(398,88,.4,1))]
    P=[P2(a,b) for a,b in(('#f0dcc8','#fbf6ea'),('#6e3440','#a5543f'),('#43203a','#743629'),('#1e1228','#40241f'),('#2f2f54','#59626b'))]
    def lantern(x,y,s=1): (not DAY) and rgl(x,y,10*s,(1,.80,.42),.8); poly([(x-1.8*s,y-2.4*s),(x+1.8*s,y-2.4*s),(x+1.2*s,y+2.4*s),(x-1.2*s,y+2.4*s)],(1,.90,.58) if not DAY else rgb('#f6e2a8')); line([(x-1.8*s,y-2.4*s),(x+1.8*s,y-2.4*s),(x+1.2*s,y+2.4*s),(x-1.2*s,y+2.4*s),(x-1.8*s,y-2.4*s)],.4*s,P2('#14101c','#23201c')); poly([(x-2.2*s,y-2.4*s),(x,y-4.6*s),(x+2.2*s,y-2.4*s)],P2('#14101c','#23201c')); line([(x,y-2.4*s),(x,y+2.4*s)],.3*s,P2('#14101c','#23201c'))
    def draw(l,h,m,t,b,s):
        [rect(x_,t,2.6,b-t,P[0]) for x_ in(l,h-2.6)]; [rect(l-1.4,y0,h-l+2.8,1.9,P[0]) for y0 in(t-1,48,67)]
        for y0 in(t+6,52,71): [ (rect(m+d-3,y0-.6,6,11.6,P[0]),rect(m+d-2.2,y0,4.4,10.6,(1,.82,.5) if not DAY else rgb('#56687e')),[rect(m+d-2.2,y0+k*3.4,4.4,.45,P[0]) for k in(1,2)],rect(m+d-.2,y0,.45,10.6,P[0]),rect(m+d-5.2,y0,1.9,10.6,P2('#14142a','#20262c')),rect(m+d+3.3,y0,1.9,10.6,P2('#14142a','#20262c')),(not DAY) and rgl(m+d,y0+5,10,(1,.75,.4),.4)) for d in(-7,7)]
        rect(m-8,t-13,16,12.4,P[0]); rect(m+3,t-13,5,12.4,(0,0,0),.12); [ (archp(m+d,1.7,t-10.6,t-2),fill(P2('#ffd48a','#56687e'))) for d in(-4.6,0,4.6)]; rect(m-9,t-14.2,18,1.6,P[0]); rect(m-5.4,t-20,10.8,6,P[0]); clockf(m,t-17,2.4); path((m-5.8,t-20),(m-5.4,t-25,m-2,t-26.6,m,t-28.4),(m+2,t-26.6,m+5.4,t-25,m+5.8,t-20)); fill(lg(m-6,0,m+6,0,(0,P2('#e0a63c','#e8b437'),1),(.35,P2('#ffe08a','#ffe07a'),1),(1,P2('#8a5a2c','#a8761f'),1))); line([(m,t-28),(m,t-32)],.5,P2('#ffe08a','#d8a83a')); [lantern(x_,t+3.4,1) for x_ in(l+7,h-7)] if 0 else [lantern(x_,44,.95) for x_ in(m,)]
    stands(facade(P,'sash','slope',brick=1,orn=lambda x,t:lantern(x+8.5,t+5.4,.7)),gate(P,30,draw,brick=1),suites(P,lambda x,y:(rect(x-2.6,y-2.4,5.2,4.8,P[0]),rect(x-1.9,y-1.8,3.8,3.6,P2('#ffd48a','#56687e')),rect(x-.2,y-1.8,.4,3.6,P[0])),brick=True),P2('#1e1228','#4a3a36'),rims(P),bh=13)
elif KIND=='philadelphia':
    setz((.84,.89,.93),(.28,.24,.46)); skyglow((.3,.3,.75),(1,.66,.42),.46)
    # the blue bridge over the Delaware, off to one side
    rows(6,CG+CB,[(5,13,6,11,.45)]); rows(9,CG+CB,[(9,19,7,12,.24)],hf=lambda x:.7+.8*math.exp(-((x-640)/60)**2)+.4*math.exp(-((x-440)/50)**2))
    BLU,BLU2=P2('#5f8cf0','#5b92bf'),P2('#2f4a9c','#35668f')
    for args in((624,12,48,P2('#2f4078','#9fc0d2'),'notch',.08,'glass',4),(642,14,60,P2('#3a4a88','#86aec6'),'taper',.05,'glass',5),(660,13,53,P2('#31407a','#a8c6d6'),'spire',.07,'glass',6),(676,13,46,P2('#4a3f66','#c9b8a4'),'pyr',.08,'vert',7),(694,12,38,P2('#2f4078','#b4cad4'),'slant',.10,'glass',8),(606,11,33,P2('#54405e','#c8a68e'),'step',.12,'grid',9),(710,12,28,P2('#54405e','#bd9a84'),'',.12,'grid',10),(478,12,27,P2('#2f4078','#a4bfcd'),'crown',.12,'glass',12),(404,12,22,P2('#54405e','#c4a28c'),'step',.14,'grid',13)): bld(*args[:4],args[4],args[5],args[6],args[7])
    # City Hall: the great stone tower with its clocks
    x=440; b=HB+1; G1,G2,G3=[P2(a,b_) for a,b_ in(('#ffe8c4','#f4efe2'),('#c2a284','#cdc5b4'),('#665070','#8f8878'))]; SL=P2('#4a4a78','#7c858c'); (not DAY) and rgl(x,30,38,(1,.84,.55),.55); rect(x-26,b-14,52,14,G2); [ (archp(x+d,1.4,b-11,b-1.4),fill(P2('#ffd48a','#6d7a88'))) for d in np.arange(-23.6,24.5,3.6)]; rect(x-26,b-15,52,1.3,G1); [ (poly([(x+d-4,b-15),(x+d-3,b-20),(x+d+3,b-20),(x+d+4,b-15)],SL),rect(x+d-3.4,b-20.6,6.8,.8,G1)) for d in(-21,21)]; rect(x-6.4,b-46,12.8,32,G2); rect(x+2.6,b-46,3.8,32,G3,.6); [rect(x+d,b-46,.9,32,G1) for d in(-6.4,-2.4,1.6,5.5)]; [ (archp(x+d,1,y0,y0+7,0),fill(P2('#ffd48a','#6d7a88'))) for d in(-3.9,0,3.9) for y0 in(b-42,b-32,b-22)]; rect(x-7.4,b-47.4,14.8,1.8,G1); rect(x-5.6,b-57,11.2,10,G2); rect(x+2,b-57,3.6,10,G3,.5); clockf(x,b-52,3.3); rect(x-6.2,b-58,12.4,1.3,G1); path((x-5.6,b-58),(x-5.4,b-63,x-2,b-65,x-1.6,b-67),(x+1.6,b-67),(x+2,b-65,x+5.4,b-63,x+5.6,b-58)); fill(SL); rect(x-1.4,b-69.4,2.8,2.6,G1); poly([(x-1,b-69.4),(x-.7,b-73),(x+.7,b-73),(x+1,b-69.4)],P2('#6a7aa0','#5f6f70')); dot(x,b-73.8,.9,P2('#6a7aa0','#5f6f70'))
    catbridge(700,812,(742,),HB-3,34,BLU,BLU2,hang=2.4,feet=11,xbar=3,wd=3.2); (not DAY) and rgl(742,HB-20,34,(.35,.55,1),.5)
    rect(280,HB-1,530,10,P2('#143528','#5f9e4a')); [rect(q_,HB+2+((q_*7)%5)*.5,5,.5,P2('#1f4a34','#7fb85a'),.8) for q_ in range(284,800,9)]; treeline(HB-2,3.2,seed=5); treeline(HB+1.4,2.7,seed=6,skip=lambda x:470<x<620,cols=[P2('#1a3a34','#4f8a46'),P2('#22443a','#6a9c4e'),P2('#5a3a38','#c88a44')])
    # Independence Hall in the middle of its lawn
    x=544; b=HB+5; BR,BR2,WH,WH2=P2('#8a4440','#b05a44'),P2('#54283a','#7c3a2c'),P2('#fff0d8','#ffffff'),P2('#b8a4ac','#d6d4cc'); RF=P2('#33305a','#6a7278'); GLW=(1,.86,.55) if not DAY else rgb('#5f7488'); (not DAY) and rgl(x,54,58,(1,.80,.5),.55)
    path((x-92,b+6),(x-60,b-2,x+60,b-2,x+92,b+6)); fill(P2('#1c4a38','#69a84e'))
    for s_ in(-1,1): l_=x+s_*48-9 if s_<0 else x+s_*48-9; rect(l_,b-13,18,13,BR); bricks(l_,l_+18,b-13,b,BR2,1.2,2.8,.5); poly([(l_-1,b-13),(l_+3,b-19),(l_+15,b-19),(l_+19,b-13)],RF); rect(l_-.6,b-13.4,19.2,1,WH); [ (rect(l_+d,b-10.4,2.4,4.4,WH),rect(l_+d+.4,b-10,1.6,3.6,GLW)) for d in(2,7.8,13.6)]; rect(x+s_*30-10,b-9,20,2,WH); [archp(x+s_*30+d,1.9,b-7,b) or fill(P2('#3a2030','#5a3028')) for d in(-7,-2.3,2.3,7)]
    rect(x-27,b-21,54,21,BR); bricks(x-27,x+27,b-21,b,BR2,1.2,2.8,.5); poly([(x-28,b-21),(x-22,b-28),(x+22,b-28),(x+28,b-21)],RF); rect(x-28,b-21.6,56,1.3,WH); [rect(x-22+k*1.7,b-30,.5,2,WH) for k in range(27)]; rect(x-22.4,b-30.4,44.8,.6,WH); [ (rect(x+d-3,b-34,4.6,7.6,BR),rect(x+d-3.4,b-34.6,5.4,1,WH)) for d in(-22,18.4+4)]
    for d in(-23,-17.6,-12.2,12.2,17.6,23): [ (rect(x+d-1.7,y0-.5,3.4,6.2,WH),rect(x+d-1.2,y0,2.4,5.2,GLW),rect(x+d-1.2,y0+2.4,2.4,.4,WH),rect(x+d-.2,y0,.4,5.2,WH)) for y0 in(b-18.4,b-8.6)]; rect(x-27,b-11,54,.8,WH)
    rect(x-8.4,b-38,16.8,38,BR); bricks(x-8.4,x+8.4,b-38,b,BR2,1.2,2.8,.5); rect(x+4.4,b-38,4,38,(0,0,0),.16); [rect(x+d,b-38,1.3,38,WH2) for d in(-8.4,7.1)]; archp(x,3.4,b-35,b-24); fill(WH); archp(x,2.6,b-34,b-24.6); fill(GLW); line([(x,b-34),(x,b-24.6)],.4,WH); line([(x-2.6,b-29),(x+2.6,b-29)],.4,WH); archp(x,3,b-20.4,b-12.6); fill(WH); archp(x,2.2,b-19.6,b-13); fill(GLW); rect(x-3,b-9,6,9,WH); rect(x-2,b-8,4,8,P2('#33203a','#3f4a54')); poly([(x-4.4,b-9),(x,b-12),(x+4.4,b-9)],WH); rect(x-9.2,b-39,18.4,1.6,WH)
    rect(x-7.2,b-48,14.4,9.2,WH); rect(x+3.2,b-48,4,9.2,WH2); clockf(x,b-43.4,3.1); [rect(x+d,b-47,1,7.6,WH2) for d in(-6.4,5.2)]; rect(x-8,b-49.2,16,1.5,WH); [ (dot(x+d,b-50.6,.8,WH),rect(x+d-.4,b-50,.8,1,WH)) for d in(-7,7)]
    rect(x-5,b-58,10,9,WH); rect(x+2,b-58,3,9,WH2); [ (archp(x+d,1.3,b-56.4,b-49.8),fill(P2('#ffd88a','#8a9aa6'))) for d in(-2.9,0.1,3)]; rect(x-5.6,b-59,11.2,1.3,WH); path((x-4.8,b-59),(x-4.6,b-62.6,x-2.6,b-63.6,x-2,b-65),(x+2,b-65),(x+2.6,b-63.6,x+4.6,b-62.6,x+4.8,b-59)); fill(WH2); rect(x-1.7,b-68,3.4,3.2,WH); path((x-1.7,b-68),(x-1.2,b-71,x-.3,b-72,x,b-77),(x+.3,b-72,x+1.2,b-71,x+1.7,b-68)); fill(WH); line([(x,b-76),(x,b-80)],.4,P2('#ffe08a','#d8a83a')); dot(x,b-79,.6,P2('#ffe08a','#d8a83a')); (not DAY) and rgl(x,b-58,22,(1,.90,.66),.65)
    rect(280,b+3.6,530,5,P2('#4a3a50','#c8b8a0')); [rect(x_,b+3.6,3.4,.9,P2('#7a6270','#e2d4bc'),.7) for x_ in np.arange(282,806,4.6)]; glowdots([(x_,b-2) for x_ in(300,330,360,390,420,612+30,672,702,732,762,790)],4.4,.8); [line([(x_,b-1.6),(x_,b+4)],.45,P2('#1c1830','#3a3f44')) for x_ in(300,330,360,390,420,642,672,702,732,762,790)]
    P=[P2(a,b_) for a,b_ in(('#ffeed4','#fffaf0'),('#74384a','#ad5a45'),('#46213a','#7a3a2c'),('#1e1430','#44261f'),('#33305a','#6a7278'))]; BZ,BZ2,BZ3=P2('#e8a860','#c08a4a'),P2('#a06838','#8a5c2c'),P2('#54303a','#523418')
    def bell(x,y,s):   # the bell, with its crack
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-4,16,(1,.76,.4),.7); rect(-8.6,-14,17.2,3,P2('#5a3438','#6a4028')); [rect(d,-14,1.6,4.6,P2('#3a2030','#4a2c1c')) for d in(-5.4,3.8)]; rect(-1.6,-11.4,3.2,2,BZ3); path((-3.6,-9.6),(-4.4,-4,-5,-1,-7.6,2.6),(-8,4,-7.8,4.6,-7,4.8),(7,4.8),(7.8,4.6,8,4,7.6,2.6),(5,-1,4.4,-4,3.6,-9.6),(1.4,-10.4,-1.4,-10.4,-3.6,-9.6)); fill(lg(-7.6,0,7.6,0,(0,BZ2,1),(.3,BZ,1),(.55,BZ2,1),(1,BZ3,1))); [line([(-w_,y_),(w_,y_)],.4,BZ3) for w_,y_ in((4.1,-6),(5,-1),(7.2,2.8))]; line([(1.8,4.8),(1.4,1.6),(2.2,-.6),(1.6,-3)],.8,(.08,.05,.06)); dot(0,5.4,1.2,BZ3); c.restore()
    def draw(l,h,m,t,b,s):
        [rect(x_,t,2.4,b-t,P[0]) for x_ in(l,h-2.4)]; [rect(l-1.4,y0,h-l+2.8,1.8,P[0]) for y0 in(t-1,54,72)]; archp(m,11,t+3.6,53.4); fill(P[0]); archp(m,9.8,t+4.8,53.4); fill(P2('#3a1c34','#5c6c7c')); (not DAY) and (archp(m,9.8,t+4.8,53.4),fill((1,.62,.30),.40)); bell(m,46,1.02)
        [ (rect(m+d-2.8,57,5.6,13,P[0]),rect(m+d-2,57.8,4,11.4,(1,.84,.52) if not DAY else rgb('#5f7488')),rect(m+d-2,63,4,.45,P[0]),rect(m+d-.2,57.8,.45,11.4,P[0])) for d in(-7.4,7.4)]; archp(m,4.6,75,b); fill(P[0]); archp(m,3.6,76,b); fill(P2('#d88a48','#4f5f70'))
        poly([(l-2,t-1),(m,t-9),(h+2,t-1)],P[0]); poly([(l+3.4,t-1.8),(m,t-7.4),(h-3.4,t-1.8)],P[1]); rect(m-4.4,t-16,8.8,8,P[0]); [ (archp(m+d,1.1,t-14.6,t-9.4),fill(P2('#ffd48a','#5f7488'))) for d in(-2.4,2.4)]; path((m-4.8,t-16),(m-4.4,t-20,m-1,t-20.6,m,t-23),(m+1,t-20.6,m+4.4,t-20,m+4.8,t-16)); fill(P[4]); line([(m,t-23),(m,t-26.4)],.5,P2('#ffe08a','#d8a83a'))
    RE_,BL_=P2('#c03a48','#c23a42'),P2('#3a56a8','#2f4f9c')
    stands(facade(P,'arch','rail',brick=1),gate(P,29,draw,brick=1),suites(P,lambda x,y:[(path((x-3.9*R_,y-3.4),(x-3.9*R_,y-3.4+7*R_,x+3.9*R_,y-3.4+7*R_,x+3.9*R_,y-3.4)),fill(co)) for R_,co in((1,RE_),(.70,P[0]),(.42,BL_))]),P2('#1e1430','#4a4038'),rims(P,lambda x,y:star(x,y,1,BL_ if int(x/8.5)%2 else RE_)),bh=13)

elif KIND=='stlouis':
    setz((.84,.89,.93),(.24,.26,.48)); skyglow((.3,.4,.85),(1,.62,.44),.42); S1,S2,S3,S4=P2('#f4f8ff','#ffffff'),P2('#b4c4e4','#d8e0e6'),P2('#6d80b4','#a4b2be'),P2('#3a4a80','#738392')
    rows(6,CG+CB,[(5,12,6,11,.45)]); rows(9,CB+CG,[(9,18,7,12,.24)],hf=lambda x:.7+.75*math.exp(-((x-544)/90)**2))
    for a_ in((502,13,31,P2('#36407a','#a4bccb'),'',.10,'glass',4),(518,13,38,P2('#5a3f58','#c4a084'),'step',.08,'grid',5),(570,14,41,P2('#4a3f66','#cbbaa2'),'crown',.08,'vert',6),(586,13,33,P2('#36407a','#9db8c8'),'round',.10,'glass',7),(604,13,29,P2('#5a3f58','#b88f76'),'pyr',.10,'grid',8),(470,13,25,P2('#5a3f58','#c0987c'),'',.12,'grid',9),(486,12,28,P2('#36407a','#b4c8d0'),'slant',.12,'glass',10),(620,12,24,P2('#36407a','#a8c0cc'),'slantr',.12,'glass',11),(400,13,21,P2('#5a3f58','#c4a084'),'step',.14,'grid',12),(690,13,22,P2('#4a3f66','#cbbaa2'),'crown',.14,'grid',13),(706,12,18,P2('#36407a','#a4bccb'),'',.14,'glass',14)): bld(*a_)
    rect(280,HB-3,530,7,P2('#143528','#66a04c')); treeline(HB-2.6,2.6,seed=4); capitol(544,HB+.6,.86,False,24,green=True)
    # the lawn that runs down to the levee, and the Arch over it all
    path((420,HB+3),(470,HB-2,618,HB-2,668,HB+3)); fill(P2('#1c4a3c','#6aa850')); treeline(HB+1,2.1,424,500,3.4,seed=12); treeline(HB+1,2.1,588,664,3.4,seed=13)
    x=544; b=HB+3; H_=72; W_=66; A_=3.0022; top_=lambda u:b-H_*(1-(math.cosh(A_*u)-1)/(math.cosh(A_)-1)); th=lambda u:1.5+3.0*abs(u)**1.3
    (not DAY) and (rgl(x,34,80,(.55,.70,1),.36),rgl(x-60,b-8,30,(1,.9,.7),.55),rgl(x+60,b-8,30,(1,.9,.7),.55)); U_=np.linspace(-1,1,140); cen=[(x+W_*u,top_(u)) for u in U_]; nor=[]
    for k in range(140): a0=cen[max(0,k-1)]; a1=cen[min(139,k+1)]; dx,dy=a1[0]-a0[0],a1[1]-a0[1]; q=math.hypot(dx,dy); nor.append((dy/q,-dx/q))
    out=[(p[0]+n[0]*th(u),p[1]+n[1]*th(u)) for p,n,u in zip(cen,nor,U_)]; inn=[(p[0]-n[0]*th(u),p[1]-n[1]*th(u)) for p,n,u in zip(cen,nor,U_)]; mid=[(p[0]-n[0]*th(u)*.15,p[1]-n[1]*th(u)*.15) for p,n,u in zip(cen,nor,U_)]
    c.save(); poly(out+inn[::-1],S2); c.move_to(*out[0]); [c.line_to(*k) for k in out[1:]+mid[::-1]]; c.close_path(); fill(lg(x-W_,0,x+W_,0,(0,S1,1),(.45,S2,1),(.55,S1,1),(1,S2,1))); c.move_to(*mid[0]); [c.line_to(*k) for k in mid[1:]+inn[::-1]]; c.close_path(); fill(lg(x-W_,0,x+W_,0,(0,S3,1),(.5,S4,1),(.7,S3,1),(1,S4,1))); [line([out[k],inn[k]],.2,S4,.55) for k in range(4,137,5)]; line(out,.45,WHT,.9); c.restore()
    # the river, the old steel-arched bridge, and a paddlewheeler
    rect(280,HB+3,530,1.6,P2('#5a4a5c','#c4b49a')); water(HB+4.2,92,((0,'#26356c','#8fb8c8'),(1,'#101a3c','#5f94ac')),g=(('#4a5ca0','#0c1636','#7a8ad0'),('#e0f0f0','#4a7c94','#ffffff')))
    IR,IR2=P2('#8a94c8','#5f7078'),P2('#c8a488','#cfc2a8')
    for x0 in(284,312,340,720,748,776): w=28; yb=HB+3.6; [line([(x0+w*u,yb-dy-6.6*math.sin(math.pi*u)) for u in np.linspace(0,1,20)],.8,IR) for dy in(0,1.9)]; [line([(x0+w*u,yb-6.6*math.sin(math.pi*u)),(x0+w*(u+.05),yb-1.9-6.6*math.sin(math.pi*(u+.05)))],.35,IR) for u in np.arange(.05,.95,.1)]; [line([(x0+w*u,yb-2-6.6*math.sin(math.pi*u)),(x0+w*u,yb-10)],.35,IR) for u in np.arange(.1,1,.1)]; rect(x0,yb-10.6,w,1.4,IR2); rect(x0,yb-10.6,w,.4,WHT,.5); rect(x0-1.8,yb-11,3.6,14,IR2); rect(x0+.6,yb-11,1.2,14,(0,0,0),.2)
    (not DAY) and glowdots([(x_,HB-7.6) for x_ in(284,298,312,326,340,354,366,720,734,748,762,776,790,802)],3.6,.7)
    if not DAY: shimmer([(x_,(.85,.92,1)) for x_ in(478,481,484,604,607,610)]*4+[(544,(1,.88,.6))]*3+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(44)],HB+4.8,7)
    def steamer(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); W1,W2,RD=P2('#e6e2f4','#ffffff'),P2('#a89cc0','#d8d4cc'),P2('#d84a50','#c43430'); LT=(1,.86,.5) if not DAY else rgb('#56687e'); (not DAY) and rgl(0,-6,26,(1,.76,.4),.5); path((-24,-3),(20,-3),(24,-5.4),(21,0),(-23,0)); fill(W1); rect(-24,-1.4,45,.7,RD)
        for k,(a_,b_,y0) in enumerate(((-21,17,-7.4),(-19,14,-11.6),(-10,6,-15.4))): rect(a_,y0,b_-a_,4.2,W2 if k%2 else W1); [rect(a_+1.4+i*2.6,y0+1.1,1.5,2.1,LT) for i in range(int((b_-a_-2)/2.6))]; rect(a_-1,y0-.6,b_-a_+2,.9,RD); [rect(a_-.6+i*2.6,y0,.3,4.2,WHT) for i in range(int((b_-a_+1)/2.6)+1)]
        for d in(8,12): rect(d-.8,-26,1.6,14,P2('#1a1830','#2a2a30')); poly([(d-1.5,-26),(d-1.1,-28),(d+1.1,-28),(d+1.5,-26)],P2('#1a1830','#2a2a30')); rect(d-.8,-23.6,1.6,.7,P2('#ffd27a','#d8b048'))
        rect(-3,-19,5,3.8,W1); rect(-2.3,-18.3,3.6,1.8,LT); c.arc(-27,-5,6.6,0,7); c.set_line_width(1.2); c.set_source_rgb(*RD); c.stroke(); [line([(-27,-5),(-27+6.4*math.cos(a_),-5+6.4*math.sin(a_))],.6,RD) for a_ in np.arange(0,6.28,math.pi/5)]; [line([(-27+6.4*math.cos(a_)-1.4*math.sin(a_),-5+6.4*math.sin(a_)+1.4*math.cos(a_)),(-27+6.4*math.cos(a_)+1.4*math.sin(a_),-5+6.4*math.sin(a_)-1.4*math.cos(a_))],1,RD) for a_ in np.arange(0,6.28,math.pi/5)]; [oval(d,y_,rx,rx*.7,WHT,.55 if DAY else .3) for d,y_,rx in((6,-31,2.6),(1,-33.6,3.4),(-6,-35.6,4.2))]; c.restore()
    steamer(652,91.4,.70); steamer(420,90.8,.42)
    P=[P2(a_,b_) for a_,b_ in(('#dfeaff','#ffffff'),('#7d90c0','#bac6d0'),('#45558c','#8494a2'),('#1c2650','#4f5f70'),('#5a6a9c','#94a4b0'))]
    def draw(l,h,m,t,b,s):   # a steel gate that sweeps up like the Arch
        rect(l-1,t-2,h-l+2,b-t+3,(0,0,0),0); [line([(l,y0),(h,y0)],.25,P[2],.8) for y0 in np.arange(t+3,b,4.4)]; [line([(x_,t),(x_,b)],.22,P[2],.6) for x_ in np.linspace(l,h,6)]
        for k,(w,y0,co) in enumerate(((14.4,t-14,P[0]),(11.8,t-8.6,P[2]),(10.4,t-6,P2('#26356c','#5a7894')))): path((m-w,b),(m-w,y0+46,m-w*.72,y0,m,y0),(m+w*.72,y0,m+w,y0+46,m+w,b)); fill(lg(m-w,0,m+w,0,(0,P[1],1),(.3,P[0],1),(.62,P[1],1),(1,P[2],1)) if k==0 else co)
        c.save(); w=10.4; y0=t-6; path((m-w,b),(m-w,y0+46,m-w*.72,y0,m,y0),(m+w*.72,y0,m+w,y0+46,m+w,b)); c.clip(); [rect(m-12,yy,24,.7,P[0],.75) for yy in np.arange(t-2,b,5.6)]; [rect(m+d-.3,t-10,.6,b-t+12,P[0],.75) for d in(-6.6,-2.2,2.2,6.6)]
        if not DAY: [r.random()<.8 and rect(m+d+.7,yy+1.4,3,3.4,(1,.86,.56),r.uniform(.45,.95)) for yy in np.arange(t-2,b-4,5.6) for d in(-6.6,-2.2,2.2)]
        else: c.rectangle(m-12,t-8,24,90); fill(lg(m-10,t,m+10,b,(0,WHT,.5),(.45,WHT,.04),(.6,WHT,.22),(1,WHT,0)))
        c.restore(); (not DAY) and rgl(m,t+20,30,(.6,.75,1),.4)
    stands(facade(P,'glass','canopy',glow=(.75,.86,1)),gate(P,24,draw),suites(P,lambda x,y:(path((x-3.4,y+3.4),(x-3.2,y-4.4,x+3.2,y-4.4,x+3.4,y+3.4),(x+2,y+3.4),(x+2,y-2.4,x-2,y-2.4,x-2,y+3.4)),fill(P[3]))),P2('#141c3c','#44525f'),rims(P),bh=13)
elif KIND=='losangeles':
    setz((.98,.80,.66),(.40,.20,.44)); 
    if DAY: c.rectangle(280,0,530,84); fill(lg(0,4,0,80,(0,(1,.86,.62),0),(.45,(1,.74,.52),.55),(.8,(1,.62,.50),.85),(1,(1,.70,.56),.95))); rgl(424,44,58,(1,.95,.72),.75); dot(424,46,8,(1,.97,.82))
    else: skyglow((.5,.2,.7),(1,.40,.46),.62)
    pic(HERE+f'/terrain6/losangeles-{"day" if DAY else "night"}.png',284,-3,520)
    # searchlights
    if not DAY:
        for x0,an in((470,-.36),(500,.22),(604,-.18),(634,.40)): c.save(); c.translate(x0,HB); c.rotate(an); c.move_to(-.6,0); c.line_to(-6,-96); c.line_to(6,-96); c.line_to(.6,0); c.close_path(); fill(lg(0,-92,0,0,(0,(1,.95,.85),0),(1,(1,.95,.85),.5))); c.restore()
    # the letters on the hill
    LX=dict(H=[(0,0,1.0,6),(2.8,0,1.0,6),(0,2.5,3.8,1.1)],O=[(0,0,1.0,6),(2.8,0,1.0,6),(0,0,3.8,1.1),(0,4.9,3.8,1.1)],L=[(0,0,1.0,6),(0,4.9,3.4,1.1)],Y=[(0,0,1.0,3),(2.8,0,1.0,3),(0,2.4,3.8,1.1),(1.4,3,1.0,3)],W=[(0,0,.9,6),(3.9,0,.9,6),(1.95,1.8,.9,4.2),(0,4.9,4.8,1.1)],D=[(0,0,1.0,6),(0,0,3.0,1.1),(0,4.9,3.0,1.1),(2.8,.8,1.0,4.4)])
    x=489; dyy=[0,.5,.9,.6,.2,.5,1.0,.7,.1]; s_=1.95; (not DAY) and rgl(546,36,58,(1,.95,.9),.38)
    for k,ch in enumerate('HOLLYWOOD'):
        y0=32+dyy[k]*1.4; w=4.8 if ch=='W' else 3.6; [rect(x+a_*s_+.6,y0+b_*s_+.6,w_*s_,h_*s_,(.30,.18,.14) if DAY else (.10,.06,.18),.6) for a_,b_,w_,h_ in LX[ch]]; [rect(x+a_*s_,y0+b_*s_,w_*s_,h_*s_,P2('#fff4ec','#ffffff')) for a_,b_,w_,h_ in LX[ch]]; [line([(x+d*s_,y0+6*s_),(x+d*s_,y0+6*s_+2)],.35,P2('#6a5480','#8a7050')) for d in(.5,3.2)]; x+=(w+1.0)*s_
    # the white observatory with its three copper domes
    def obs(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); W1,W2,W3=P2('#fff0dc','#fffaf0'),P2('#c8a8b4','#e4d6c2'),P2('#7a5a80','#a8967e'); CU,CU2=P2('#5a8a90','#6f8f84'),P2('#2f4a68','#47685e'); (not DAY) and rgl(0,-8,30,(1,.84,.56),.7); path((-34,3),(-24,-1,24,-1,34,3)); fill(P2('#3a2850','#8a7a4e')); rect(-22,-7,44,7,W2); rect(-22,-7,44,.8,W1); [archp(d,1,-5.2,-.4) or fill((1,.84,.5) if not DAY else rgb('#7a7a80')) for d in np.arange(-19.5,20,3)]; rect(-8,-11,16,11,W2); rect(-8,-11,16,.8,W1); rect(3.4,-11,4.6,11,W3,.5); [rect(d,-9.4,1.4,6,(1,.84,.5) if not DAY else rgb('#7a7a80')) for d in(-5.6,-2.6,.6,3.6)]; [ (rect(d-w,-h_,2*w,h_-6,W2),(c.arc(d,-h_,w,math.pi,0),c.close_path(),fill(lg(d-w,0,d+w,0,(0,CU2,1),(.35,CU,1),(1,CU2,1)))),line([(d-w*.2,-h_),(d-w*.12,-h_-w)],.4,W3)) for d,w,h_ in((0,6.8,13),(-18.4,3.6,8.6),(18.4,3.6,8.6))]; c.restore()
    obs(713,43,.86)
    rows(6,CG+CB,[(4,10,6,11,.40)]); rows(9,CB+CG,[(7,14,7,12,.24)],hf=lambda x:.75+.6*math.exp(-((x-552)/70)**2))
    for a_ in((548,14,31,P2('#3a3478','#a8bcc8'),'crown',.05,'glass',4,None,None,.62),(566,14,27,P2('#5a3560','#d8b896'),'step',.06,'vert',5),(532,13,27,P2('#42387a','#8fa8b8'),'round',.06,'glass',6),(582,13,24,P2('#3a3478','#b4c4c8'),'slant',.08,'glass',7),(516,13,22,P2('#6a3a5c','#caa080'),'step',.08,'grid',8),(598,12,20,P2('#5a3560','#c8a688'),'crown',.10,'grid',9),(500,12,18,P2('#42387a','#a0b4c0'),'slantr',.10,'glass',10),(614,12,17,P2('#42387a','#98b0bc'),'',.12,'glass',11)): bld(*a_)
    # the old white city hall with its stepped pyramid top
    x=478; b=HB; W1,W2,W3=P2('#ffe8d4','#fff8ea'),P2('#c09cb0','#e2d2ba'),P2('#6a4a78','#a4907a'); (not DAY) and rgl(x,b-24,22,(1,.82,.55),.5); rect(x-10,b-9,20,9,W2); rect(x-5.4,b-26,10.8,17,W2); rect(x+2,b-26,3.4,17,W3,.55); [rect(x+d,b-25,.8,24,W1) for d in(-5,-3,-1,1,3)]; [rect(x+d,yy,.7,1.5,(1,.84,.5) if not DAY else rgb('#7a7a80')) for d in(-4,-2,0,2,4) for yy in np.arange(b-23.6,b-10,2.8)]; [poly([(x-5.4+k*.95,b-26-k*1.5),(x+5.4-k*.95,b-26-k*1.5),(x+5-k*.95,b-27.5-k*1.5),(x-5+k*.95,b-27.5-k*1.5)],W1 if k%2 else W2) for k in range(5)]; line([(x,b-33),(x,b-36)],.4,W1)
    treeline(HB+1,2.0,seed=4,cols=[P2('#1f1a40','#5f6a3a'),P2('#2a2048','#75803f')])
    rect(280,HB+1,530,14,P2('#2a1a40','#c89a72')); [rect(x_,HB+1.4+q_*2.1,9,.5,P2('#ff9a5a','#e0b890'),.55) for q_ in range(5) for x_ in range(284,806,14)]
    if not DAY: [dot(r.uniform(284,806),HB+1.6+r.random()*9,r.uniform(.3,.65),r.choice([(1,.86,.5),(1,.6,.35),(1,.95,.8)]),r.uniform(.5,1)) for _ in range(420)]
    for x_,h_,l_ in((300,40,-3),(312,50,2),(326,36,4),(338,46,-3),(442,38,-4),(452,49,3),(632,47,3),(642,36,-3),(752,45,-3),(764,53,3),(778,39,4),(790,47,-2)): palm(x_,HB+8,h_,l_,.62,False,int(x_))
    P=[P2(a_,b_) for a_,b_ in(('#ffe0b0','#fff6de'),('#8a5a74','#e2c8a0'),('#4f3060','#b08c5f'),('#24143c','#6f5438'),('#e0a040','#d8a440'))]; GD=P2('#ffcf6a','#d8a440'); TLQ=P2('#4fd0c8','#3f9c98')
    def fan_(x,y,R_,n=7,cols=None):
        for k in range(n): a0=math.pi+math.pi*k/n; a1=a0+math.pi/n; c.move_to(x,y); c.arc(x,y,R_,a0,a1); c.close_path(); fill((cols or [GD,P[0],TLQ])[k%3 if k<=n/2 else (n-1-k)%3])
        c.arc(x,y,R_,math.pi,0); c.set_line_width(.5); c.set_source_rgb(*P[3]); c.stroke()
    def draw(l,h,m,t,b,s):
        for k,(w,y0) in enumerate(((17.4,t+16),(13.6,t+4),(9.6,t-7),(5.6,t-15))): rect(m-w,y0,2*w,b-y0,P[1]); rect(m-w,y0,1.4,b-y0,P[0]); rect(m+w-1.6,y0,1.6,b-y0,P[2]); rect(m-w-.6,y0-1.2,2*w+1.2,1.7,GD)
        [rect(m+d-.8,t-12,1.6,b-t+12,P[0]) or rect(m+d+.3,t-12,.5,b-t+12,P[2]) for d in(-3.6,0,3.6)]; [ (rect(m+d-1.5,y0,3,14,(1,.80,.46) if not DAY else rgb('#5f7078')),rect(m+d-1.5,y0+6.6,3,.6,GD),(not DAY) and rgl(m+d,y0+7,9,(1,.70,.40),.45)) for d in(-10.6,10.6) for y0 in(t+10,t+30,t+50)]
        fan_(m,t-7.6,8.6); fan_(m,t+16,12.6,9); star(m,t-19.6,4,GD); (not DAY) and rgl(m,t-19,15,(1,.82,.45),.7); rect(l-1,b-17,h-l+2,8,P2('#2a1238','#8c3a34')); [ (dot(l+(h-l)*k/12,yy,.62,(1,.95,.78)),(not DAY) and rgl(l+(h-l)*k/12,yy,3,(1,.76,.36),.5)) for k in range(13) for yy in(b-17,b-9)]; star(m,b-13,2.8,GD); star(m-8,b-13,1.8,P[0]); star(m+8,b-13,1.8,P[0])
    stands(facade(P,'deco','bulbs',orn=lambda x,t:fan_(x,t-.2,5.4)),gate(P,27,draw),suites(P,lambda x,y:fan_(x,y+3,3.7,5)),P2('#24143c','#6f5438'),rims(P,lambda x,y:star(x,y,1.1,GD)),bh=12)
elif KIND=='dallas':
    setz((.84,.90,.95),(.20,.24,.46)); skyglow((.2,.35,.8),(.95,.55,.45),.40); GRN=(.30,1,.50)
    if DAY:   # tall summer clouds
        q=random.Random(4)
        for x_,y_,s_ in((330,52,1.0),(420,44,1.25),(505,54,.8),(640,42,1.35),(735,50,1.05),(790,46,.9)):
            cloud(x_,y_,s_)
    rows(6,CG+CB,[(4,10,6,11,.45)]); rows(9,CG+CB,[(8,16,7,12,.24)],hf=lambda x:.8+.9*math.exp(-((x-600)/70)**2))
    for a_ in((612,15,55,P2('#2c3a74','#8fb8cc'),'',.05,'glass',4),(594,14,46,P2('#4a3f66','#c4b29a'),'crown',.07,'vert',5),(648,14,48,P2('#36407a','#a8c4d0'),'spire',.07,'glass',6),(664,13,41,P2('#4a3f66','#d0bfa6'),'step',.09,'grid',7),(680,14,37,P2('#2c3a74','#9cbccb'),'round',.10,'glass',8),(698,13,30,P2('#5a4260','#c09a80'),'',.12,'grid',9),(576,13,33,P2('#36407a','#b8ccd4'),'slantr',.10,'glass',10),(714,12,25,P2('#36407a','#a0bccb'),'slant',.12,'glass',11),(560,12,25,P2('#5a4260','#c4a084'),'step',.12,'grid',12),(730,12,19,P2('#4a3f66','#cbbaa2'),'crown',.14,'grid',13)): bld(*a_)
    # the slab outlined in green, and the faceted glass prism
    x=630; w=14; h_=63; y=HB-h_; bld(x,w,h_,P2('#1c2858','#7fa6b8'),'',.02,'glass',21,p=.4); G_=GRN if not DAY else rgb('#4fae7a'); [neon([(x+d,y),(x+d,HB)],.55,G_) for d in(-w/2,w/2)]; neon([(x-w/2,y),(x+w/2,y)],.55,G_); (not DAY) and rgl(x,y+22,40,GRN,.26); line([(x-3,y),(x-3,y-7)],.4,P2('#8a94c8','#8a98a4')); line([(x+3,y),(x+3,y-5)],.4,P2('#8a94c8','#8a98a4'))
    x=542; poly([(x-8,HB),(x-8,HB-34),(x-1,HB-46),(x+8,HB-30),(x+8,HB)],P2('#3a5494','#a8d0e0')); poly([(x-1,HB-46),(x+8,HB-30),(x+8,HB),(x+1.5,HB)],P2('#22346c','#6a98b0')); poly([(x-8,HB-34),(x-1,HB-46),(x-3.4,HB-16)],P2('#5a78b8','#cfe8f0')); [line([(x-8,y_),(x+8,y_)],.2,WHT,.4 if DAY else .16) for y_ in np.arange(HB-29,HB,2)]; (not DAY) and [r.random()<.4 and rect(x+d,y_,1.1,.9,WN(r),.9) for y_ in np.arange(HB-28,HB-2,2) for d in np.arange(-7,7,1.8)]
    # Reunion Tower and its ball of lights
    x=498; b=HB+1; ST1,ST2=P2('#c4cce4','#eef0ee'),P2('#5f6a9c','#a4a8ac'); by=b-54; (not DAY) and rgl(x,by,34,(1,.86,.52),.75); [rect(x+d-1.3,by,2.6,54,ST1) or rect(x+d+.4,by,.9,54,ST2) for d in(-4.4,4.4)]; rect(x-1.8,by,3.6,54,ST2); rect(x-1.8,by,1,54,ST1); [rect(x-5.6,yy,11.2,1.2,ST2) for yy in(b-42,b-30,b-18,b-6)]; rect(x-9,by+7.4,18,2.6,ST1); rect(x-8.2,by+3.4,16.4,4,(1,.84,.5) if not DAY else rgb('#5a7488')); [rect(x-8.2+k*2.05,by+3.4,.4,4,ST2) for k in range(9)]; rect(x-8.8,by+2.4,17.6,1.2,ST1)
    R_=11.2; c.save(); g_=C.RadialGradient(x-3,by-6,1,x,by-2,R_*1.1); [g_.add_color_stop_rgba(t_,*rgb(k_),al_) for t_,k_,al_ in(((0,'#fff6d8',.85),(.6,'#e8a848',.6),(1,'#7a4a30',.7)) if not DAY else ((0,'#ffffff',.75),(.6,'#b4c4cc',.55),(1,'#788a96',.75)))]; c.arc(x,by-2,R_,0,7); c.set_source(g_); c.fill(); c.restore()
    for i in range(-3,4):   # the frame, a light at every joint
        yy=by-2+R_*math.sin(i*math.pi/7.4); rr=R_*math.cos(i*math.pi/7.4); line([(x-rr,yy),(x+rr,yy)],.3,P2('#ffd890','#6f808c'))
    for j_ in range(-3,4): u=j_/3.4; c.move_to(x,by-2-R_); c.curve_to(x+u*R_*1.33,by-2-R_*.8,x+u*R_*1.33,by-2+R_*.8,x,by-2+R_); c.set_line_width(.3); c.set_source_rgb(*P2('#ffd890','#6f808c')); c.stroke()
    [dot(x+R_*math.cos(i*math.pi/7.4)*math.sin(j_*math.pi/8),by-2+R_*math.sin(i*math.pi/7.4),.62 if DAY else .8,(1,1,1) if DAY else (1,.98,.82)) for i in range(-3,4) for j_ in range(-4,5)]; (not DAY) and [rgl(x+R_*math.cos(i*math.pi/7.4)*math.sin(j_*math.pi/8),by-2+R_*math.sin(i*math.pi/7.4),2.4,(1,.86,.5),.5) for i in range(-3,4) for j_ in range(-3,4)]; line([(x,by-13),(x,by-19)],.5,ST1)
    for a_ in((452,12,24,P2('#36407a','#aec6d2'),'',.12,'glass',22),(438,12,19,P2('#5a4260','#c8a88c'),'step',.14,'grid',23),(466,11,17,P2('#4a3f66','#d0c2aa'),'crown',.14,'grid',24),(400,12,14,P2('#36407a','#b4c8d2'),'slant',.18,'glass',25)): bld(*a_)
    treeline(HB+1,2.4,seed=5); rect(280,HB+3,530,12,P2('#17402f','#7fae58')); water(HB+5.4,92,((0,'#26356c','#8fc0d4'),(1,'#101a3c','#5a9cb8')),n=300)
    if not DAY: shimmer([(498,(1,.86,.5)),(494,(1,.86,.5)),(502,(1,.86,.5)),(624,GRN),(637,GRN)]*3+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(40)],HB+6)
    P=[P2(a_,b_) for a_,b_ in(('#ffeccc','#fbf3e0'),('#8a7478','#d2c1a0'),('#4f4560','#a08c6a'),('#201c38','#5a4c38'),('#5a6a94','#8a98a2'))]; STL=P2('#8f9cc4','#7f8c94')
    def draw(l,h,m,t,b,s):
        bricks(l,h,t,b,P[2],3.6,8.6,.5); [rect(l-1.4,y0,h-l+2.8,2,P[0]) for y0 in(t-1,t+30,t+48)]; [line([(l+1.4,y0),(h-1.4,y1)],1,STL) for y0,y1 in((t+3,t+29),(t+29,t+3))]; c.arc(m,t+16,10.6,0,7); fill(P[0]); c.arc(m,t+16,9,0,7); fill(P2('#26346c','#3f5f8c')); star(m,t+16.4,8.4,P2('#ffe9b8','#ffffff')); (not DAY) and rgl(m,t+16,18,(1,.9,.65),.5)
        for d in(-9,0,9): archp(m+d,3.3,t+34,t+47.6); fill(P[0]); archp(m+d,2.5,t+35,t+47.6); fill((1,.82,.5) if not DAY else rgb('#56687e')); (not DAY) and rgl(m+d,t+42,8,(1,.74,.4),.4)
        archp(m,7,t+54,b); fill(P[0]); archp(m,5.6,t+55.4,b); fill(P2('#d88a48','#4f5f70')); poly([(l-2.6,t-1),(m,t-10),(h+2.6,t-1)],STL); poly([(l+3,t-1.8),(m,t-8),(h-3,t-1.8)],P2('#26346c','#5f7484')); [line([(l+3+(m-l-3)*u,t-1.8-6.2*u),(l+3+(m-l-3)*u,t-1.8)],.5,STL) or line([(h-3-(h-3-m)*u,t-1.8-6.2*u),(h-3-(h-3-m)*u,t-1.8)],.5,STL) for u in(.3,.6,.9)]; rect(m-1,t-17,2,8,STL); star(m,t-19.4,4.6,P2('#ffe9b8','#d8b048')); (not DAY) and rgl(m,t-19,14,(1,.86,.5),.6)
    stands(facade(P,'arch','canopy',orn=lambda x,t:star(x,t+1.1,2.2,P[0])),gate(P,27,draw),suites(P,lambda x,y:star(x,y,3,P2('#26346c','#3f5f8c'))),P2('#201c38','#5a4c38'),rims(P,lambda x,y:star(x,y,1.1,P[3])),bh=13)
elif KIND=='sanfrancisco':
    setz((.82,.89,.94),(.26,.28,.52)); skyglow((.3,.3,.8),(1,.55,.45),.44); pic(HERE+f'/terrain6/sanfrancisco-{"day" if DAY else "night"}.png',286,-1,520)
    FG=WHT if DAY else (.52,.54,.80); q=random.Random(4)
    def fog(x0,x1,y,h,n,a=.16):
        for _ in range(n): oval(q.uniform(x0,x1),y+q.gauss(0,h*.5),q.uniform(9,26),q.uniform(1.4,3.6),FG if DAY or q.random()<.7 else (1,.66,.5),a*q.uniform(.5,1.4))
    fog(290,640,56,9,80)
    water(HB-8,92,((0,'#2a3a78','#9fd0e2'),(.4,'#1c2a5c','#5aa4c6'),(1,'#0e1838','#3a86b0')),n=760,g=(('#4a5ca8','#0c1636','#8a7ac0'),('#e0f4f8','#2f7aa0','#ffffff','#6ab4d0')))
    # the bridge itself, low fog round its feet
    O1,O2,O3=P2('#ff7a52','#d8502c'),P2('#b43c34','#a83820'),P2('#6a2038','#74260f'); yd=HB-13.6; TX=(486,622)
    def tw_(t_):
        for d in(-4.6,4.6): rect(t_+d-1.7,yd-44,3.4,56,O1); rect(t_+d+.5,yd-44,1.2,56,O3,.7); rect(t_+d-2.3,yd-20,4.6,32,O1); rect(t_+d+.9,yd-20,1.4,32,O3,.7)
        for k,(y0,h_) in enumerate(((yd-43,4.6),(yd-32.6,4.4),(yd-22,4.2),(yd-10.6,4))): rect(t_-4.6,y0,9.2,h_,O1); [rect(t_-3.6+i*1.5,y0+.8,.5,h_-1.4,O3,.8) for i in range(5)]; rect(t_-4.6,y0+h_-.6,9.2,.6,O3)
        line([(t_-3.4,yd+2),(t_+3.4,yd+11)],.8,O2); line([(t_+3.4,yd+2),(t_-3.4,yd+11)],.8,O2); rect(t_-7.6,yd+11,15.2,4,P2('#6a6a94','#c8bca4')); (not DAY) and (rgl(t_,yd-22,30,(1,.50,.30),.62),dot(t_-4.6,yd-45,.6,(1,.3,.3)),dot(t_+4.6,yd-45,.6,(1,.3,.3)))
    catbridge(292,800,TX,yd,42,O1,O3,sag=.94,hang=3.0,deck=2.0,twr=tw_,cc=O1); [line([(x_,yd+2),(x_+3,yd+4.4),(x_+6,yd+2)],.4,O2) for x_ in np.arange(292,800,6)]; line([(292,yd+4.4),(800,yd+4.4)],.6,O2); (not DAY) and glowdots([(x_,yd-1) for x_ in np.arange(296,800,8.5)],3.6,.75)
    fog(300,560,yd+7,5,56,.20); fog(560,790,yd+4,4,30,.14); fog(470,505,yd-15,6,12,.20); fog(606,640,yd-24,5,10,.16)
    # Alcatraz out in the water
    x=553; b=HB-1; path((x-24,b+1),(x-21,b-4,x-12,b-5,x-7,b-7),(x+5,b-7.6),(x+14,b-6,x+20,b-3,x+25,b+1)); fill(P2('#2c2f58','#8a8468')); path((x-24,b+1),(x-10,b-2,x+8,b-1,x+25,b+1)); fill(P2('#1c2046','#5f6a4a')); rect(x-9,b-11.6,16,4.4,P2('#6a6a94','#dccfb4')); [rect(x-8+k*1.7,b-10.6,.8,1.6,(1,.84,.5) if not DAY else rgb('#6d7278')) for k in range(9)]; rect(x+10,b-13,1.5,7,P2('#c8c8e4','#ffffff')); (not DAY) and (dot(x+10.7,b-13.6,.8,(1,.97,.8)),rgl(x+10.7,b-13.6,9,(1,.9,.6),.8)); rect(x-14,b-9.4,3,3.4,P2('#5a5a84','#c4b498'))
    # the city on its hills, to the right
    path((640,HB+6),(668,HB-3,690,HB-9,718,HB-10),(752,HB-10,780,HB-5,812,HB-2),(812,HB+8)); fill(P2('#24244c','#8a9a64'))
    for a_ in((694,12,26,P2('#36407a','#b0c6d0'),'',.08,'glass',4,HB-6),(708,12,34,P2('#4a3f66','#c8b69e'),'step',.08,'grid',5,HB-7),(742,13,38,P2('#36407a','#9cbccc'),'round',.06,'glass',6,HB-7),(758,12,30,P2('#5a4260','#c4a48a'),'crown',.08,'grid',7,HB-6),(774,12,24,P2('#36407a','#b4c8d0'),'slant',.10,'glass',8,HB-4),(790,12,17,P2('#4a3f66','#d0c0a8'),'',.10,'grid',9,HB-2),(680,11,16,P2('#4a3f66','#cbbaa2'),'',.10,'grid',10,HB-4)): bld(*a_)
    x=725; b=HB-6; W1,W2=P2('#f0ecff','#ffffff'),P2('#8f8ab8','#c0c4c6'); (not DAY) and rgl(x,b-40,22,(.85,.9,1),.5); poly([(x-8,b),(x,b-64),(x,b)],W1); poly([(x,b),(x,b-64),(x+8,b)],W2); poly([(x-5.4,b-24),(x-4.6,b-40),(x-2.4,b-40),(x-2.4,b-24)],W1); poly([(x+5.4,b-24),(x+4.6,b-40),(x+2.4,b-40),(x+2.4,b-24)],W2); [rect(x-8*(1-(b-y_)/64)+.8,y_,16*(1-(b-y_)/64)-1.6,.8,(1,.86,.52) if not DAY and r.random()<.6 else P2('#3a3a68','#7a90a0'),.85) for y_ in np.arange(b-47,b,2.2)]; (not DAY) and (dot(x,b-64,.7,WHT),rgl(x,b-64,7,WHT,.8))
    # painted ladies in a row, and a cable car climbing past
    treeline(HB+1,2.2,646,806,3.2,seed=8); COL=[('#7a88c8','#8fb4cc'),('#c88ab0','#e8b0b4'),('#d8c88a','#f0dfa0'),('#7ab8a4','#a4ccb4'),('#c8a0d8','#cdb4dc'),('#e0a078','#efbf98'),('#88a8d8','#a8c8e0')]
    def lady(x,y,s,k): c.save(); c.translate(x,y); c.scale(s,s); a_,b_=COL[k%7]; co=P2(a_,b_); dk=tuple(v*.66 for v in co); W_=P2('#efe6f4','#ffffff'); GL=(1,.84,.5) if not DAY else rgb('#5f7488'); rect(-5,-13,10,13,co); rect(3,-13,2,13,dk); poly([(-5.6,-13),(0,-20.4),(5.6,-13)],co); line([(-5.9,-12.8),(0,-20.6),(5.9,-12.8)],.9,W_); dot(0,-15.4,1.4,W_); dot(0,-15.4,.9,GL); rect(-5.4,-13.2,10.8,.7,W_); rect(-4.2,-11.8,4.6,8.6,W_); [rect(-3.7+i*1.35,yy,.95,2.8,GL) for i in range(3) for yy in(-11,-7)]; rect(-4.5,-7.7,5.2,.6,dk); rect(1.6,-11,2.2,3.2,W_); rect(2,-10.6,1.4,2.4,GL); rect(1.5,-5.6,2.4,5.6,W_); rect(1.9,-5,1.6,5,P2('#3a2050','#7a4a38')); [rect(.8,-1.2+i*.5,3.6,.5,W_) for i in range(3)]; c.restore()
    [lady(654+k*9.6,HB+7.4-k*.42,.92,k) for k in range(7)]
    def ccar(x,y,s): c.save(); c.translate(x,y); c.rotate(-.05); c.scale(s,s); RD,CR,WD_=P2('#d8404a','#b8302c'),P2('#ffe0a8','#f6e6c4'),P2('#7a4a3a','#8a5a34'); (not DAY) and rgl(0,-5,16,(1,.8,.45),.6); rect(-10,-10.4,20,1.5,CR); rect(-8.6,-11.6,17.2,1.3,RD); rect(-9,-3.6,18,3,RD); rect(-9,-2.4,18,.5,CR); [rect(-9+k*3.6,-9,.7,5.6,WD_) for k in range(6)]; [rect(-8+k*3.6,-8.4,2.4,3.4,(1,.88,.56) if not DAY else rgb('#6a8088')) for k in range(5)]; [dot(d,0,1.1,P2('#14101c','#23201c')) for d in(-5.6,5.6)]; dot(-10,-5,.8,(1,.95,.75)); c.restore()
    ccar(752,HB+6.8,1.0); path((736,HB+8),(760,HB+7,790,HB+6,812,HB+6),(812,HB+14),(736,HB+14)); fill(P2('#3a3458','#b4aa98')); line([(738,HB+8.8),(812,HB+7.4)],.35,P2('#8a8ab0','#6f6a62'))
    [sailb(x_,y_,s_,m_) for x_,y_,s_,m_ in((350,87,.52,1),(540,88.8,.74,1),(572,86,.46,-1),(402,90,.64,-1),(318,90.4,.6,1),(500,91,.5,-1))]
    if not DAY: shimmer([(x_,(1,.55,.35)) for x_ in(480,484,488,492,616,620,624,628)]*2+[(x_,(1,.86,.55)) for x_ in np.arange(300,640,9)],HB-1,8)
    P=[P2(a_,b_) for a_,b_ in(('#ff9a70','#ee7a52'),('#b43c34','#c0452a'),('#74223a','#8a2f1a'),('#2a1024','#4a180e'),('#6a2038','#9a3820'))]
    def draw(l,h,m,t,b,s):
        rect(l-1,t-14,h-l+2,b-t+16,(0,0,0),0); rect(l,t,h-l,b-t,P2('#2a2a58','#a8c4d0')); (not DAY) and (rect(l,t,h-l,b-t,(1,.55,.35),.18))
        for d in(l+5.4,h-5.4): rect(d-5.4,t-14,10.8,b-t+14,P[1]); rect(d-5.4,t-14,2,b-t+14,P[0]); rect(d+3.2,t-14,2.2,b-t+14,P[2]); [rect(d+q_,t-12,.7,b-t+12,P[2],.8) for q_ in(-1.8,.6)]; rect(d-4.2,t-17,8.4,3.2,P[0]); rect(d-3,t-19.4,6,2.6,P[1])
        for y0 in(t-10,t+12,t+34,t+55): rect(l+10,y0,h-l-20,7.4,P[1]); rect(l+10,y0,h-l-20,1.1,P[0]); rect(l+10,y0+6.4,h-l-20,1,P[2]); [rect(l+11.4+k*2.6,y0+1.9,1.1,3.8,P[2]) for k in range(int((h-l-22)/2.6)+1)]
        (not DAY) and (rgl(m,t+16,34,(1,.5,.3),.45),[ (dot(d,t-19.8,.9,(1,.4,.35)),rgl(d,t-19.8,6,(1,.4,.35),.8)) for d in(l+5.4,h-5.4)])
    def orn(x,t): line([(x-8.5,t-6.6),(x-4.2,t-2.4),(x,t-1.2),(x+4.2,t-2.4),(x+8.5,t-6.6)],.8,P[0]); [line([(x+d,t-1.2-abs(d)**1.7*.143),(x+d,t)],.25,P[0]) for d in(-6.4,-4.2,-2.1,0,2.1,4.2,6.4)]; rect(x+7.7,t-7.4,1.6,8,P[1])
    stands(facade(P,'truss','none',orn=orn),gate(P,28,draw),suites(P,lambda x,y:(rect(x-2.9,y-3,1.6,6,P[0]),rect(x+1.3,y-3,1.6,6,P[0]),rect(x-2.9,y-2,5.8,1.1,P[0]),rect(x-2.9,y+.8,5.8,1.1,P[0]))),P2('#2a1024','#4a2a20'),rims(P),bh=13)

elif KIND=='miami':
    setz((.84,.94,.95),(.34,.16,.48)); skyglow((.5,.15,.8),(1,.30,.62),.60); PK_,CY,VI,YE=[k if not DAY else hz3(k,WHT,.30) for k in((1,.32,.70),(.20,.92,1),(.62,.40,1),(1,.80,.35))]
    if DAY: [cloud(*k) for k in((326,50,.8),(404,40,1.1),(498,33,.75),(676,37,1.15),(764,48,.9))]
    CM=['#cfe0e6','#e6eef0','#b4d4de','#f0e8dc','#a8ccd8'] if DAY else ['#2c2a68','#38306e','#262f66','#44306a','#303872']
    rows(6,CM,[(5,13,6,11,.38)],wins=('glass','grid')); rows(9,CM,[(12,25,7,11,.18)],hf=lambda x:.75+.85*math.exp(-((x-548)/78)**2)+.35*math.exp(-((x-668)/40)**2),wins=('glass','vert','grid'),tops=('','','round','slant','slantr','crown'))
    for a_ in((548,13,55,P2('#33408a','#9fd0e0'),'slantr',.03,'glass',4),(532,12,44,P2('#4a348a','#e8eef0'),'round',.05,'glass',5),(564,13,47,P2('#2c3a80','#b8dce6'),'crown',.05,'glass',6),(518,12,36,P2('#33408a','#a4d4e2'),'slant',.07,'glass',7),(580,12,39,P2('#56348a','#f2ece0'),'step',.06,'vert',8),(596,12,32,P2('#2c3a80','#a8d8e4'),'round',.08,'glass',9),(504,12,28,P2('#56348a','#efe6d8'),'',.08,'grid',10),(612,12,27,P2('#33408a','#c0e0e8'),'slantr',.10,'glass',11),(664,12,32,P2('#33408a','#a8d6e2'),'round',.10,'glass',12),(678,12,25,P2('#4a348a','#f0eadf'),'step',.10,'vert',13),(440,12,24,P2('#33408a','#b4dce6'),'slant',.12,'glass',14)):
        bld(*a_); (not DAY) and a_[0] in(548,564,532,580,664) and (neon([(a_[0]-a_[1]/2,HB-a_[2]+(6 if a_[4] in('slantr','round') else 3)),(a_[0]+a_[1]/2,HB-a_[2]+(1 if a_[4]=='slantr' else 6 if a_[4]=='round' else 3))],.5,[PK_,CY,VI,PK_,CY][[548,564,532,580,664].index(a_[0])]))
    water(HB-3,92,((0,'#4a2a86','#8fe6e2'),(.35,'#2a2470','#3fc4cc'),(1,'#141048','#1f9fb8')),n=760,g=(('#a03f9c','#141048','#3f8ac8'),('#e6fffb','#1f9fb0','#ffffff','#5fe0dc')))
    # low causeway far across the bay
    rect(286,HB-3.4,524,1,P2('#6a4a9c','#eae4d6')); [rect(x_,HB-2.6,.8,1.8,P2('#54408a','#cfc8ba')) for x_ in np.arange(288,806,6)]
    if not DAY: shimmer([(a_+r.uniform(-6,6),r.choice([PK_,CY,VI,(1,.86,.6)])) for a_ in list(np.arange(500,625,3))+list(np.arange(640,690,5))+list(np.arange(300,500,9))+list(np.arange(700,800,8)) for _ in(0,1)],HB-1.6,9)
    # a low sandy point with palms on each side, and water between it and the gates' feet
    [path((x0,HB+7),(x0+d*6,HB+3.6,x0+d*26,HB+3.2,x0+d*40,HB+5.4),(x0+d*48,HB+6.6,x0+d*52,HB+8,x0+d*54,HB+9.4),(x0,HB+14)) or fill(P2('#6a4a80','#f6e4bc')) for x0,d in((312,1),(776,-1))]; GM=[P2('#1c3a4a','#3f8f5c'),P2('#234a52','#5aa866')]; treeline(HB+4.6,1.7,318,350,3,seed=5,cols=GM); treeline(HB+4.6,1.7,738,770,3,seed=6,cols=GM)
    def yacht(x,y,s,m=1): c.save(); c.translate(x,y); c.scale(s*m,s); W1,W2=P2('#f0e8ff','#ffffff'),P2('#a898d0','#cfdce0'); GL=(1,.86,.6) if not DAY else rgb('#2f6a80'); (not DAY) and rgl(0,-4,20,(.6,.8,1),.45); path((-20,-3),(16,-4.4),(20,-4.6,23,-5.4,25,-6),(22,-1,17,0),(-18,0)); fill(W1); path((-19.4,-1.4),(18.6,-1.2),(17,0),(-18,0)); fill(CY if not DAY else rgb('#2f8a9c')); poly([(-15,-3),(-12,-7.4),(9,-7.4),(14,-4.2)],W2); poly([(-13,-4),(-11,-6.6),(8,-6.6),(11.4,-4.5)],GL); poly([(-9,-7.4),(-6.4,-10.8),(3,-10.8),(7,-7.4)],W1); poly([(-6.6,-8),(-5,-10),(2.2,-10),(4.6,-8)],GL); line([(-3,-10.8),(-4.4,-15)],.7,W1); rect(-7,-12,8,.8,W1); c.restore()
    yacht(446,90.4,.78); yacht(636,90,.66,-1); yacht(566,87.4,.36); [sailb(x_,y_,s_,m_,co) for x_,y_,s_,m_,co in((506,90.4,.70,1,P2('#ff9ad0','#ffb4c4')),(410,87,.42,1,None),(604,88,.46,-1,P2('#8adcff','#8fe0dc')),(682,88,.5,1,None))]
    for x_,h_,l_ in((322,25,-3),(332,31,3),(343,24,5),(745,24,-5),(756,31,-3),(766,25,3)): palm(x_,HB+7,h_,l_,.46,False,int(x_))
    P=[P2(a_,b_) for a_,b_ in(('#f0ecff','#ffffff'),('#8d86bc','#efe9de'),('#463f7c','#b4ac9e'),('#1c1846','#5a6a72'),('#3fb8cc','#4fb8b8'))]
    def draw(l,h,m,t,b,s):
        rect(l-1,t-1,h-l+2,b-t+2,(0,0,0),0); path((l-1,b),(l-1,t+8),(l-1,t+1,l+4,t-3,l+10,t-3),(h-10,t-3),(h-4,t-3,h+1,t+1,h+1,t+8),(h+1,b)); fill(lg(l,0,h,0,(0,hz3(P[1],WHT,.4),1),(.3,P[1],1),(.7,P[1],1),(1,tuple(v*.78 for v in P[1]),1)))
        for y0 in(t+5,t+24,t+43): rect(l-1,y0,h-l+2,1.4,P[0]); rect(l-1,y0+2.2,h-l+2,.8,P[4]); [ (path((x0,y0+13.6),(x0,y0+6),(x0,y0+4.6,x0+.6,y0+4.6,x0+1.4,y0+4.6),(x0+6,y0+4.6),(x0+7,y0+4.6,x0+7.4,y0+4.8,x0+7.4,y0+6),(x0+7.4,y0+13.6)),fill((1,.80,.52) if not DAY else rgb('#5f9cac')),[rect(x0,y0+4.6+k*3,7.4,.5,P[0]) for k in(1,2)],(not DAY) and rgl(x0+3.7,y0+9,9,(1,.6,.6),.45)) for x0 in(l+1.2,h-8.6)]
        w=5.4; rect(m-w,t-12,2*w,b-t+12,P[0]); [rect(m+d,t-12,.8,b-t+12,P[4]) for d in(-3.4,-.4,2.6)]; path((m-w,t-12),(m-w,t-17,m+w,t-17,m+w,t-12)); fill(P[4]); rect(m-.5,t-19.4,1,4,P[0]); 
        for d,cN in((-w-1,PK_),(w+1,PK_)): neon([(m+d,b-2),(m+d,t-11.4)],.8,cN)
        c.arc(m,t-11.6,w+1,math.pi,0); c.set_line_width(.8); c.set_source_rgb(*PK_); c.stroke(); neon([(l+1,t),(m-w-3,t)],.8,CY); neon([(m+w+3,t),(h-1,t)],.8,CY); (not DAY) and (rgl(m,t+8,30,PK_,.22),dot(m,t-19.2,1,WHT),rgl(m,t-19.2,6,CY,.8))
        for k,ch in enumerate('MIAMI'): txt(ch,m,t+9+k*7.4,7,P2('#a0205c','#d8406c'))
    def orn(x,t): neon([(x-7.4,t+1.1),(x+7.4,t+1.1)],.6,CY)
    stands(facade(P,'deco','canopy',glow=(1,.84,.62),orn=orn),gate(P,21,draw),suites(P,lambda x,y:(c.arc(x,y+2.6,3.4,math.pi,0),c.close_path(),fill(P[4]),c.arc(x,y+2.6,2,math.pi,0),c.close_path(),fill(P[0]))),P2('#1c1846','#4a5a62'),rims(P,lambda x,y:dot(x,y,.8,P[4])),bh=13)
elif KIND=='minneapolis':
    setz((.82,.88,.94),(.18,.26,.44))
    if not DAY:   # northern lights
        q=random.Random(5)
        for lay,(cA,cB,ph) in enumerate((((.25,1,.62),(.30,.70,1),0),((.35,1,.75),(.72,.40,1),2.1),((.3,.95,.6),(.4,.6,1),4))):
            for x_ in np.arange(292,800,2.2): u=(x_-544)/256; y0=30-lay*7+9*math.sin(x_*.021+ph)+5*math.sin(x_*.052+ph*2); h_=20+9*math.sin(x_*.09+ph)+6*math.sin(x_*.23); al=.20*(.55+.45*math.sin(x_*.035+ph*1.7))*(1-abs(u)**4); c.rectangle(x_,y0-h_,2.3,h_+4); fill(lg(0,y0-h_,0,y0+4,(0,cB,0),(.45,cB,al*.7),(.85,cA,al*1.5),(1,cA,0)))
        skyglow((.1,.3,.5),(.75,.55,.5),.30,40)
    rows(6,CG+CB,[(5,13,6,11,.45)]); rows(9,CG+CB,[(10,20,7,12,.24)],hf=lambda x:.75+.8*math.exp(-((x-556)/72)**2),)
    for a_ in((556,14,53,P2('#2c3f7c','#8fb8d0'),'crown',.04,'glass',4),(538,14,50,P2('#54466a','#d8c4a0'),'step',.05,'vert',5),(574,14,47,P2('#4a4a7c','#c4ccd0'),'round',.06,'vert',6),(590,13,37,P2('#2c3f7c','#a4c4d4'),'slant',.08,'glass',7),(522,12,33,P2('#2c3f7c','#a8c6d4'),'slantr',.08,'glass',8),(604,12,30,P2('#5a4260','#c4a084'),'step',.10,'grid',9),(506,12,26,P2('#5a4260','#b8947c'),'pyr',.10,'grid',10),(618,12,23,P2('#36407a','#b0c8d2'),'',.12,'glass',11),(490,12,21,P2('#36407a','#9cbccc'),'crown',.12,'glass',12)): bld(*a_)
    FALL=[P2(a_,b_) for a_,b_ in(('#2a3a3a','#4f8446'),('#4a3438','#c8782e'),('#5a3a34','#dc9a34'),('#4a2430','#b04a30'),('#243438','#6d9a48'))]
    treeline(HB-3,2.8,seed=5,cols=FALL)
    # the old mills and their silos on the bank
    G1,G2,G3=[P2(a_,b_) for a_,b_ in(('#e8d0b0','#f0e4c8'),('#8a7478','#cbb894'),('#4f4460','#94805f'))]; BRK,BRK2=P2('#7a3a40','#ac5e44'),P2('#4a2438','#7a3c2c')
    def mill(x,m):
        c.save(); c.translate(x,HB+1); c.scale(m,1); [ (c.rectangle(k*5.4,-26,5.4,26),fill(lg(k*5.4,0,k*5.4+5.4,0,(0,G3,1),(.35,G1,1),(1,G3,1)))) for k in range(6)]; rect(-.6,-27.4,33.6,1.8,G1); rect(6,-33,14,6,G2); [rect(7.4+k*3,-31.6,1.6,2.6,(1,.84,.5) if not DAY else rgb('#6a7a84')) for k in range(4)]; rect(-28,-20,28,20,BRK); bricks(-28,0,-20,0,BRK2,1.3,3,.5); rect(-28.6,-21,29.2,1.4,G1); [rect(-26+i*4.4,-17.6+j_*5.8,2.4,3.6,(1,.82,.48) if not DAY and r.random()<.75 else P2('#33284a','#5a6d7c')) for i in range(6) for j_ in range(3)]
        for d in(-24,-6): rect(d,-29,1.2,8,P2('#2a2440','#3a3f44'))
        m>0 and rect(-25,-30.4,20.4,5.2,P2('#2a1c34','#4a2a24')); c.restore(); xx=x-14.8*m
        if m<0: rect(xx-7,HB-29,14,9,BRK); bricks(xx-7,xx+7,HB-29,HB-20,BRK2,1.3,3,.5); rect(xx-7.8,HB-30,15.6,1.3,G1); [rect(xx+d,HB-26.6,2.2,3.6,(1,.82,.48) if not DAY else rgb('#5a6d7c')) for d in(-5,-1.1,2.8)]; line([(xx-11,HB-20),(xx-11,HB-36)],1.8,BRK2); return
        neon([(xx-10.2,HB-29.4),(xx+10.2,HB-29.4),(xx+10.2,HB-24.2),(xx-10.2,HB-24.2)],.4,(1,.70,.35),True); txt('FLOUR MILL',xx,HB-26,3,(1,.86,.6) if not DAY else rgb('#ffe6b8')); (not DAY) and rgl(xx,HB-26,16,(1,.6,.3),.5)
    mill(352,1); mill(742,-1)
    # the falls, and the long curve of stone arches in front of the city
    water(HB-1,92,((0,'#22386c','#86b8d4'),(.4,'#182a58','#4a8cb4'),(1,'#0c1838','#3a7aa4')),n=640); W_=WHT if DAY else (.78,.86,1)
    for x0,x1 in((296,404),(684,796)):
        rect(x0,HB-.8,x1-x0,6.4,W_,.85); [rect(x_,HB-.8,r.uniform(.4,1.3),r.uniform(3,6.4),P2(r.choice(['#8fb0e0','#6a8ac8']),r.choice(['#c4dcea','#9cc4dc'])),.7) for x_ in np.arange(x0,x1,1.5)]; [oval(r.uniform(x0,x1),HB+6+r.uniform(-.6,1),r.uniform(3,8),r.uniform(.8,1.8),W_,.5) for _ in range(34)]
    archbridge(398,690,13,HB-3.6,HB+8.4,G1,G2,G3,pier=4.2)
    (not DAY) and ([rgl(398+292/13*(k+.5),HB+5,9,(1,.72,.38),.55) for k in range(13)],glowdots([(398+292/13*k,HB-6.6) for k in range(14)],4.4,.85)); [line([(398+292/13*k,HB-3.6),(398+292/13*k,HB-6.4)],.4,P2('#1c1830','#3a3f44')) for k in range(14)]
    if not DAY: shimmer([(398+292/13*(k+.5)+d,(1,.80,.5)) for k in range(13) for d in(-3,0,3)]+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(30)],HB+8.4,4)
    treeline(HB+7,2.6,284,330,3.4,seed=8,cols=FALL); treeline(HB+7,2.6,764,806,3.4,seed=9,cols=FALL)
    P=[G1,G2,G3,P2('#201c38','#54483a'),P2('#4a5a8c','#6d8c84')]
    def draw(l,h,m,t,b,s):
        [rect(l-1.6,y0,h-l+3.2,2,P[0]) for y0 in(t-1,t+25,t+48)]
        for y0,y1,w in((t+4,t+25,5.4),(t+28.6,t+48,5.4)):
            for d in(-8.4,8.4): archp(m+d,w+1.4,y0,y1); fill(P[0]); archp(m+d,w,y0+1.5,y1); fill((1,.78,.44) if not DAY else rgb('#5a7084')); [rect(m+d+q_,y0+1.5,.5,y1-y0-1.5,P[0]) for q_ in(-1.9,1.5)]; (not DAY) and rgl(m+d,(y0+y1)/2,12,(1,.70,.36),.45)
        archp(m,9.4,t+53,b); fill(P[0]); archp(m,7.8,t+54.6,b); fill(P2('#d88a48','#4f6474')); [ (rect(x_-4,t-9,8,8.4,P[1]),rect(x_-4.8,t-10,9.6,1.7,P[0]),[rect(x_-4.6+k*2.6,t-12.4,1.7,2.6,P[0]) for k in range(4)]) for x_ in(l+4,h-4)]; path((m-9,t-1),(m-9,t-13,m+9,t-13,m+9,t-1)); fill(P[4]); [line([(m+d,t-1),(m+d*.3,t-9.8)],.35,P[2]) for d in(-6.4,-3.2,0,3.2,6.4)]; line([(m,t-10),(m,t-16)],.6,P[0]); (not DAY) and rgl(m,t-6,16,(.4,.9,.8),.35)
        for k in range(16): dot(m+(k-7.5)*2.6+r.uniform(-.8,.8),b+1-r.random()*3,1.9,r.choice(FALL))
    stands(facade(P,'arch','slope',brick=1),gate(P,27,draw,brick=1),suites(P,lambda x,y:(archp(x,3.4,y-3,y+4),fill(P[0]),archp(x,2.3,y-1.9,y+4),fill(P[3])),brick=True),P2('#201c38','#54483a'),rims(P),bh=13)
elif KIND=='denver':
    setz((.80,.88,.95),(.32,.22,.44)); skyglow((.45,.3,.7),(1,.55,.45),.42); ridge([(280,47),(308,37),(326,43),(338,39.5),(344,41),(361,31.5),(384,42),(400,36.5),(414,42),(440,29.5),(452,34.5),(462,31),(468,32.5),(487,23),(500,30),(506,28.5),(530,38),(546,33),(562,38),(596,27.5),(616,37),(634,32.5),(650,39),(676,28.5),(690,34),(696,32.5),(712,41),(730,33),(744,38.5),(764,30.5),(784,41),(797,37),(811,44)],46,[P2('#3d4678','#a4bad2'),P2('#343c6c','#b6cadb'),P2('#8f85b4','#f3f7fa'),P2('#262c5c','#7f9bbd')],seed=5,shade=.44,spurs=1)
    ridge([(280,61),(304,55),(326,60),(350,53),(376,59),(404,54.5),(430,60),(458,55),(490,60),(520,54),(552,60),(584,55),(612,60),(640,54.5),(668,59),(700,53),(730,60),(760,54.5),(786,59),(811,54)],30,[P2('#2a3260','#8ca8bd'),P2('#262e56','#9cb5c2'),P2('#2a3260','#8ca8bd'),P2('#1c2348','#6d8ca8')],seed=8,rough=.7,shade=.38,spurs=0)
    hills(71,1.8,P2('#1f294a','#7f9e90'),seed=6,f=1.3)
    mist(44,76,.62); closer(1.42)
    rows(6,CG+CB,[(4,10,6,11,.16)]); hf=lambda x:.8+.7*math.exp(-((x-566)/70)**2); rows(9,CG+CB,[(7,15,7,12,.05)],hf=hf)
    for a_ in((592,14,37,P2('#2c3a74','#5f9cbc'),'',.04,'glass',4),(576,13,34,P2('#54426a','#c49a6e'),'crown',.05,'vert',5),(606,13,29,P2('#36407a','#7fb2cc'),'slant',.06,'glass',7),(544,13,26,P2('#36407a','#6a9cba'),'step',.06,'glass',8),(620,12,24,P2('#5a4260','#b4744e'),'step',.08,'grid',9),(530,12,21,P2('#5a4260','#c08a60'),'',.08,'grid',10),(634,12,18,P2('#36407a','#8fbccc'),'round',.08,'glass',11),(516,12,17,P2('#36407a','#5f8caa'),'slantr',.10,'glass',12)): bld(*a_)
    # the tower with the curved top
    x=560; w=16; h_=41; y=HB-h_; C1,C2,C3=P2('#4a5a9c','#a4d4e6'),P2('#33407c','#6aa4c0'),P2('#1c2450','#3a6c88'); c.save(); path((x-w/2,HB),(x-w/2,y+9),(x-w/2,y+2,x-w*.2,y,x,y),(x+w*.2,y,x+w/2,y+2,x+w/2,y+9),(x+w/2,HB)); c.set_source(lg(x-w/2,0,x+w/2,0,(0,C1,1),(.55,C2,1),(1,C3,1))); c.fill_preserve(); c.clip(); [rect(x-w/2+.6+k*1.5,y,.6,h_,C3,.75) for k in range(11)]; (not DAY) and [r.random()<.55 and rect(x-w/2+.6+k*1.5,yy,.7,1.3,WN(r),.9) for yy in np.arange(y+7,HB-1,2) for k in range(11)]; path((x-w/2,y+9),(x-w/2,y+2,x-w*.2,y,x,y),(x+w*.2,y,x+w/2,y+2,x+w/2,y+9),(x+w*.3,y+5.4,x-w*.3,y+5.4,x-w/2,y+9)); fill(C1); c.restore(); (not DAY) and rgl(x,y+4,12,(.6,.75,1),.4)
    c.restore()
    PG=[P2('#0f2c2c','#24563a'),P2('#143632','#33704a'),P2('#33402c','#8aa04a')]
    treeline(HB-1.4,2.6,seed=5,cols=PG);
    rect(280,HB+1.6,530,12,P2('#1a3a30','#6fa550')); path((280,HB+6),(380,HB+2.6,500,HB+8,620,HB+4.6),(700,HB+2.6,760,HB+6,812,HB+4),(812,HB+8),(740,HB+10,680,HB+7,610,HB+8.6),(500,HB+12,380,HB+7,280,HB+10)); fill(P2('#3a4f94','#8fc4de')); [rect(r.uniform(290,800),HB+5+r.random()*4,r.uniform(2,6),.4,WHT,.4) for _ in range(40)]
    pines(HB+8,286,350,4.4,17,seed=2); pines(HB+8,350,398,7,12,seed=3); pines(HB+8,690,740,7,12,seed=5); pines(HB+8,740,808,4.4,17,seed=6); (not DAY) and glowdots([(x_,HB+1) for x_ in(410,430,508,530,552,574,596,618,640,662)],3.8,.7)
    P=[P2(a_,b_) for a_,b_ in(('#f0c0a0','#ecc4a0'),('#7a4048','#b4643f'),('#4a2438','#84402a'),('#22142a','#4a2418'),('#3a4a4a','#5a7a62'))]; TB,TB2=P2('#6a4438','#94643c'),P2('#3a2430','#64401f')
    def orn(x,t): poly([(x-5.6,t+.4),(x,t-5.4),(x+5.6,t+.4)],TB); poly([(x-3.8,t+.3),(x,t-3.7),(x+3.8,t+.3)],P2('#ffc27a','#6d8894')); line([(x,t-3.7),(x,t+.3)],.6,TB2); line([(x-6.4,t+.9),(x,t-5.9),(x+6.4,t+.9)],1.1,TB2)
    def draw(l,h,m,t,b,s):
        q=random.Random(6); yy=t
        while yy<b:   # rough sandstone blocks
            hh=q.uniform(2.6,4.2); xx=l
            while xx<h: ww=min(q.uniform(4,8.6),h-xx); k_=q.uniform(.86,1.16); rect(xx+.25,yy+.25,ww-.5,hh-.5,tuple(min(1,v*k_) for v in P[1])); rect(xx+.25,yy+.25,ww-.5,.5,WHT,.12); xx+=ww
            yy+=hh
        [rect(x_-1.8,t-3,3.6,b-t+3,TB) or rect(x_+.7,t-3,1.1,b-t+3,TB2) for x_ in(l+1.4,h-1.4)]; [rect(l-3,y0,h-l+6,2.6,TB) or rect(l-3,y0+1.9,h-l+6,.7,TB2) for y0 in(t-1,t+31,t+52)]
        poly([(m-13,t+31),(m-13,t+15),(m,t+4),(m+13,t+15),(m+13,t+31)],TB); poly([(m-11.4,t+30),(m-11.4,t+15.8),(m,t+6.2),(m+11.4,t+15.8),(m+11.4,t+30)],(1,.74,.40) if not DAY else rgb('#64808e')); [line([(m+d,t+6+abs(d)*.84),(m+d,t+30)],.9,TB2) for d in(-6,0,6)]; line([(m-11.4,t+20),(m+11.4,t+20)],.9,TB2); (not DAY) and rgl(m,t+20,20,(1,.66,.32),.5)
        [ (rect(m+d-3.4,t+36,6.8,12,TB),rect(m+d-2.5,t+37,5,10.2,(1,.74,.40) if not DAY else rgb('#64808e')),line([(m+d,t+37),(m+d,t+47)],.6,TB2)) for d in(-8,8)]; archp(m,6.6,t+57,b); fill(TB); archp(m,5,t+58.6,b); fill(P2('#d88a48','#3f4f58'))
        poly([(l-6,t),(m,t-20),(h+6,t),(h+6,t+2.6),(m,t-16.8),(l-6,t+2.6)],TB); poly([(l-6,t-.6),(m,t-20.6),(h+6,t-.6),(h+4,t-.6),(m,t-19),(l-4,t-.6)],P[4]); poly([(l+.5,t),(m,t-15.4),(h-.5,t)],TB2); poly([(l+4,t-1),(m,t-13),(h-4,t-1)],(1,.74,.40) if not DAY else rgb('#7a98a4')); [line([(m+d,t-13+abs(d)*.92),(m+d,t-1)],1,TB) for d in(-7,0,7)]; line([(l+2,t-1),(h-2,t-1)],1.4,TB)
    stands(facade(P,'truss','slope',brick=None,orn=orn),gate(P,28,draw),suites(P,lambda x,y:(poly([(x-4,y+3.4),(x-1.2,y-2.6),(x+.6,y+.4),(x+1.8,y-1),(x+4.2,y+3.4)],P[3]),poly([(x-2.3,y-.2),(x-1.2,y-2.6),(x-.1,y-.7),(x-1.1,y-.2)],P[0])),brick=True),P2('#22142a','#4a3428'),rims(P),bh=15)
elif KIND=='atlanta':
    setz((.86,.92,.92),(.44,.24,.42)); skyglow((.5,.25,.6),(1,.60,.38),.66)
    rows(6,CG+CB,[(5,12,6,11,.45)]); GR_=[P2(a_,b_) for a_,b_ in(('#14302c','#2f7a3c'),('#1c3a34','#46924a'),('#24463a','#66aa52'),('#183630','#3a8644'))]
    treeline(HB-6,3.8,seed=3,cols=GR_); rows(9,CG+CB,[(11,22,7,12,.24)],hf=lambda x:.75+.6*math.exp(-((x-540)/90)**2)+.3*math.exp(-((x-660)/50)**2))
    # the tall one with the open spire, then its neighbours
    x=544; b=HB; h_=52; A1,A2,A3=P2('#ffcfa0','#f0dcc0'),P2('#7a5068','#c08e74'),P2('#4a3050','#8a5f4c'); bld(x,15,h_,P2('#6a4460','#b98a70'),'',.02,'vert',4,p=.6); y=b-h_; [poly([(x-7.5+k*1.45,y-k*2),(x+7.5-k*1.45,y-k*2),(x+6.8-k*1.45,y-k*2-2),(x-6.8+k*1.45,y-k*2-2)],P2('#ffc27a','#d8a878') if k%2==0 else A2) for k in range(5)]; line([(x,y-9),(x,y-20)],.9,P2('#ffd890','#e2c088')); (not DAY) and (rgl(x,y-6,24,(1,.72,.36),.85),dot(x,y-20,.7,(1,.4,.35)),rgl(x,y-20,5,(1,.4,.35),.8))
    for a_ in((560,13,44,P2('#36407a','#a4c0cc'),'round',.05,'glass',5),(528,13,41,P2('#4a3f6c','#d4c4ac'),'pyr',.05,'grid',6),(576,13,36,P2('#33407c','#8fb0c4'),'crown',.07,'glass',7),(512,13,35,P2('#33407c','#a8c4d0'),'slant',.07,'glass',8),(592,12,29,P2('#6a4460','#c49a80'),'step',.09,'grid',9),(496,12,27,P2('#6a4460','#c8a890'),'step',.10,'grid',10),(650,13,38,P2('#33407c','#9cbccb'),'slantr',.07,'glass',11),(666,13,33,P2('#5a4468','#e0d0b4'),'spire',.08,'vert',12),(636,12,27,P2('#6a4460','#c09478'),'crown',.10,'grid',13),(682,12,26,P2('#33407c','#b0c8d0'),'round',.10,'glass',14),(608,12,22,P2('#33407c','#9cb8c6'),'',.12,'glass',15)): bld(*a_)
    x=690+22; bld(x,11,39,P2('#33407c','#7f9cb0'),'',.08,'glass',16); c.arc(x,HB-41,5.4,0,7); fill(P2('#4a5aa0','#a4c4d0')); rect(x-6.4,HB-42,12.8,2,P2('#ffd890','#dfe8ea')); (not DAY) and rgl(x,HB-41,11,(.5,.6,1),.6)   # the round tower with the turning crown
    # the wheel
    wx,wy,R_=616,HB-15.6,15; WC=P2('#ffe0c8','#ffffff'); (not DAY) and rgl(wx,wy,26,(1,.55,.4),.55); [line([(wx+d,HB+2),(wx,wy)],1,WC) for d in(-8,8)]; [line([(wx,wy),(wx+R_*math.cos(a_),wy+R_*math.sin(a_))],.2,WC,.9) for a_ in np.arange(0,6.28,math.pi/11)]
    for rr,w_ in((R_,1.1),(R_-1.5,.35)): c.arc(wx,wy,rr,0,7); c.set_line_width(w_); c.set_source_rgb(*(P2('#ff8a5a','#ffffff') if w_>1 else WC)); c.stroke()
    [rect(wx+(R_+1.2)*math.cos(a_)-1,wy+(R_+1.2)*math.sin(a_)-.8,2,2,P2('#c8d8ff','#4f86a4')) for a_ in np.arange(0,6.28,math.pi/11)]; dot(wx,wy,1.4,WC)
    rect(280,HB-2,530,8,GR_[1]); treeline(HB-2,4.4,seed=6,cols=GR_,st=3.4); path((392,HB+4),(412,HB-4,470,HB-4,492,HB+4)); fill(P2('#1c4a34','#74b552')); capitol(442,HB-1.6,.98,True,29)
    rect(280,HB+3,530,12,P2('#1a4030','#74b552')); path((500,HB+14),(520,HB+6,570,HB+3.6,600,HB+3.4),(612,HB+3.4),(590,HB+7,560,HB+10,560,HB+14)); fill(P2('#5a4a5c','#e2d2b0')); treeline(HB+3.4,3.4,284,396,4.2,seed=11,cols=GR_); treeline(HB+3.4,3.4,632,806,4.2,seed=12,cols=GR_)
    PINK=[rgb(k) for k in(('#f7c0b4','#f2a498','#fde0d4','#e98c84','#fff0e6') if DAY else ('#c87890','#a85a7c','#e09aa0','#84406c','#f0b8b0'))]
    def peach(x,y,s,sd):
        q=random.Random(sd); TK=P2('#2a1a2c','#6a4838'); line([(x,y),(x-.2*s,y-3*s),(x-1.8*s,y-5.6*s)],.7*s,TK); line([(x-.2*s,y-2.6*s),(x+1.9*s,y-5.4*s)],.5*s,TK)
        for k in range(60): a_=q.uniform(0,6.3); d=q.random()**.6; px,py=x+math.cos(a_)*d*4.6*s,y-6.4*s+math.sin(a_)*d*3*s; dot(px,py,s*q.uniform(.55,1.2),PINK[3] if py>y-5.4*s and q.random()<.6 else PINK[q.choice([0,0,1,2,4])])
    [peach(x_,HB+8.4,s_,k) for k,(x_,s_) in enumerate(((304,1.5),(330,1.25),(356,1.5),(384,1.2),(410,1.35),(478,1.2),(502,1.0),(610,1.0),(640,1.3),(668,1.2),(694,1.45),(722,1.25),(752,1.5),(782,1.3)))]
    P=[P2(a_,b_) for a_,b_ in(('#ffeadc','#ffffff'),('#8a4a50','#b8674e'),('#4f2840','#84402f'),('#221630','#4a2a22'),('#4a4a70','#6d7a80'))]
    def draw(l,h,m,t,b,s):
        rect(l+2,t+12,h-l-4,b-t-12,(0,0,0),.10); [ (rect(m+d-3.2,y0-.6,6.4,h_+1.2,P[0]),rect(m+d-2.4,y0,4.8,h_,(1,.82,.52) if not DAY else rgb('#5f7884')),rect(m+d-.25,y0,.5,h_,P[0]),rect(m+d-2.4,y0+h_/2,4.8,.5,P[0]),(not DAY) and rgl(m+d,y0+h_/2,10,(1,.72,.42),.45)) for d in(-6.4,6.4) for y0,h_ in((t+16,15),(t+38,13))]; rect(l-1,t+34,h-l+2,1.4,P[0]); [rect(l+k*2.2,t+31.4,.6,2.8,P[0]) for k in range(17)]
        [shaft(x_,2.3,t+13,b-9,P[0],P2('#d8b8b8','#ece8e2'),P2('#8a6a84','#b4b0ac')) or rect(x_-3.3,t+11.4,6.6,2,P[0]) or rect(x_-3.2,b-9.4,6.4,2.4,P[0]) for x_ in(l+2.2,m-12*0-.0,h-2.2)]; rect(l-3,t+5,h-l+6,7,P[0]); rect(l-3,t+11.4,h-l+6,.7,(0,0,0),.2); poly([(l-4,t+5),(m,t-7),(h+4,t+5)],P[0]); poly([(l+1.6,t+4),(m,t-5),(h-1.6,t+4)],P[1]); c.arc(m,t+1.4,2.6,0,7); fill(P[0]); c.arc(m,t+1.4,1.8,0,7); fill((1,.82,.52) if not DAY else rgb('#5f7884'))
        rect(m-4.4,t-14,8.8,9,P[0]); [archp(m+d,1,t-12.4,t-6) or fill(P2('#ffd48a','#5f7884')) for d in(-2.4,2.4)]; path((m-5,t-14),(m-4.4,t-19,m-1.4,t-20.6,m,t-23),(m+1.4,t-20.6,m+4.4,t-19,m+5,t-14)); fill(P2('#c8a050','#d8a83a')); line([(m,t-22.6),(m,t-26)],.5,P2('#ffe08a','#d8a83a')); rect(m-5,b-15,10,15,P[0]); rect(m-3.8,b-13.8,7.6,14,P2('#3a2040','#4a3430'))
        q=random.Random(3); [dot(q.uniform(l-3,h+3),b-1-abs(q.gauss(0,3)),q.uniform(1.6,3),q.choice(GR_)) for _ in range(46)]; [dot(l+q.gauss(0,1.4),t+34+q.random()*34,q.uniform(.9,1.9),q.choice(GR_)) for _ in range(40)]; [dot(q.uniform(l-3,h+3),b-3-abs(q.gauss(0,3)),q.uniform(.6,1.1),q.choice(PINK)) for _ in range(26)]
    def orn(x,t): [dot(x+8.5+r.uniform(-3,3),t+2.4+r.uniform(-1,2.6),r.uniform(.8,1.7),r.choice(GR_)) for _ in range(9)]; [dot(x+8.5+r.uniform(-3,3),t+2.6+r.uniform(-1,2),.7,r.choice(PINK)) for _ in range(3)]
    stands(facade(P,'sash','rail',brick=1,orn=orn),gate(P,27,draw,brick=1),suites(P,lambda x,y:(dot(x,y,3,PINK[1]),dot(x-.7,y-.7,1.6,PINK[2]),path((x+.4,y-2.8),(x+1.4,y-4.6,x+3,y-4.4,x+3.4,y-3.8),(x+2.4,y-2.8,x+1.4,y-2.6,x+.4,y-2.8)),fill(GR_[2])),brick=True),P2('#221630','#4a3a34'),rims(P),bh=13)

elif KIND=='paris':
    setz((.90,.90,.92),(.34,.28,.44)); skyglow((.4,.35,.75),(1,.66,.40),.60)
    HB0=HB; HB-=4.6
    if DAY: [cloud(x_,y_,s_,'#fffaf4','#eadfe2') for x_,y_,s_ in((330,44,.9),(424,34,1.0),(640,30,1.05),(772,42,.95))]
    S1,S2,S3=P2('#ffe6ba','#fbf3e0'),P2('#c8a478','#e2d3b4'),P2('#6d5468','#a89878'); ZN,ZN2,ZN3=P2('#5a6494','#8a9cb0'),P2('#363e6c','#647a92'),P2('#8f9ac8','#b0c0cc'); GL=(1,.84,.50) if not DAY else rgb('#6d8294')
    # Montmartre and the white basilica
    path((284,HB),(312,HB-8,336,HB-23,366,HB-24),(396,HB-24,420,HB-9,452,HB)); fill(P2('#22284c','#a8b48c')); q=random.Random(3)
    for k in range(90): x_=q.uniform(292,444); top_=HB-23*max(0,1-((x_-366)/82)**2); y_=q.uniform(top_+1,HB); h_=q.uniform(3,5.5); rect(x_,y_-h_,4.6,h_+1,hz3(S2,HAZE,.35)); rect(x_-.2,y_-h_-1.6,5,1.8,hz3(ZN,HAZE,.35)); (not DAY) and q.random()<.6 and rect(x_+q.uniform(.6,3),y_-h_+1.2,.9,1.1,WN(q),.8)
    treeline(HB-22,1.7,340,392,3,seed=5)
    def sacre(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); W1,W2,W3=P2('#fff4e2','#ffffff'),P2('#ccb8c0','#e6e2da'),P2('#7a6a90','#b4b0ae'); (not DAY) and rgl(0,-12,30,(1,.90,.72),.7)
        def egg(d,yb,w,h): rect(d-w*.86,yb-w*.9,w*1.72,w*.9,W2); [rect(d+u*w-.22,yb-w*.8,.44,w*.66,W3) for u in(-.5,0,.5)]; path((d-w,yb-w*.9),(d-w*1.08,yb-h*.62,d-w*.5,yb-h*.9,d,yb-h),(d+w*.5,yb-h*.9,d+w*1.08,yb-h*.62,d+w,yb-w*.9)); fill(lg(d-w,0,d+w,0,(0,W2,1),(.35,W1,1),(1,W3,1))); [line([(d-w*.8,yb-h*f_),(d+w*.8,yb-h*f_)],.2,W3,.5) for f_ in(.5,.62)]; rect(d-w*.16,yb-h-1.6,w*.32,1.8,W1); line([(d,yb-h-1.4),(d,yb-h-3)],.3,W1)
        rect(-13,-11,26,11,W2); rect(-13,-11,26,.7,W1); [ (archp(d,1.7,-8.6,0),fill(W3),archp(d,1.7,-8.6,0),fill(GL if not DAY else W3,.5)) for d in(-5,0,5)]; rect(-13.6,-12,27.2,1.2,W1); egg(-10.4,-11,3.1,10.4); egg(10.4,-11,3.1,10.4); egg(0,-12,5.8,21); c.restore()
    sacre(366,HB-22,.94)
    # rows of cream houses under blue-grey roofs
    def haus(x,w,h,b,t,sd,shop=False):
        q=random.Random(sd); y=b-h; A,B,D=[hz3(k,HAZE,t) for k in(S1,S2,S3)]; Z1,Z2=hz3(ZN,HAZE,t),hz3(ZN2,HAZE,t); rect(x,y,w,h,B); rect(x,y,1,h,A); rect(x+w-1,y,1,h,D,.5); poly([(x-.2,y),(x+1.2,y-5.6),(x+w-1.2,y-5.6),(x+w+.2,y)],Z1); poly([(x+w*.7,y),(x+w*.7,y-5.6),(x+w-1.2,y-5.6),(x+w+.2,y)],Z2); rect(x+.8,y-6.2,w-1.6,.8,hz3(ZN3,HAZE,t)); [rect(x+w*u,y-9.2,2,3.4,B) or [rect(x+w*u+k*.8,y-10,.45,.9,hz3(rgb('#b0603f') if DAY else rgb('#6a3a48'),HAZE,t)) for k in range(3)] for u in(.12,.76)]
        n=max(2,int(w//3.6)); 
        for i in range(n):
            xx=x+w*(i+.5)/n; rect(xx-.95,y-4.4,1.9,3.6,A); rect(xx-.6,y-3.8,1.2,2.9,GL if DAY or q.random()<.7 else Z2)
            for j_ in range(int(h//5)): rect(xx-1,y+1.2+j_*5,2,3.7,A); rect(xx-.65,y+1.6+j_*5,1.3,3.2,GL if DAY or q.random()<.72 else hz3(rgb('#3a3454'),HAZE,t)); rect(xx-1.3,y+4.2+j_*5,2.6,.6,P2('#1c1830','#3f4650'),.85)
        [rect(x,y+j_*5+5.1,w,.45,A) for j_ in range(int(h//5))]; rect(x-.3,y-.4,w+.6,.9,A)
        if shop: rect(x+.6,b-5,w-1.2,5,(1,.74,.42) if not DAY else rgb('#5a4a40')); AW=P2(*q.choice([('#a83a4a','#b8343a'),('#2f5a8a','#2f5f8a'),('#2f7a5a','#2f7a52')])); poly([(x+.4,b-5.8),(x+w-.4,b-5.8),(x+w+.2,b-3.4),(x-.2,b-3.4)],AW); [poly([(x+.4+k*2.6,b-5.8),(x+1.7+k*2.6,b-5.8),(x+1.6+k*2.7,b-3.4),(x+.2+k*2.7,b-3.4)],WHT,.75) for k in range(int(w//2.6))]; (not DAY) and rgl(x+w/2,b-2,w*.7,(1,.7,.4),.4)
    q=random.Random(8)
    for t,h0,h1,b,a0,a1 in((.42,11,16,HB,440,806),(.18,14,20,HB+2,284,806)):
        x=a0
        while x<a1: w=q.uniform(10,15); (not(500<x+w/2<590)) and haus(x,w,q.uniform(h0,h1),b,t,q.randrange(999),t<.3); x+=w
    # the Arc
    def arcde(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-13,34,(1,.78,.42),.75); rect(-16,-29,32,29,S2); rect(-16,-29,1.6,29,S1); rect(11,-29,5,29,S3,.5); archp(0,5.4,-20,0); fill(P2('#4a3450','#8f8a86')); archp(0,5.4,-20,0); c.set_line_width(.8); c.set_source_rgb(*S1); c.stroke(); rect(-17,-24.6,34,1.7,S1); rect(-16.6,-30.4,33.2,1.8,S1); [rect(-15+k*2.6,-28,1.7,2.4,S3,.6) for k in range(12)]; [ (rect(d-3.2,-22,6.4,3.8,S1),rect(d-2.6,-21.4,5.2,2.6,S3,.6),path((d-2.6,-4),(d-3,-10),(d-1,-15.4),(d+1.4,-15),(d+2.8,-9),(d+2.4,-4)),fill(S1),path((d-1,-4),(d-.6,-12),(d+1,-12),(d+1.4,-4)),fill(S3,.55),rect(d-3.6,-4,7.2,4,S1)) for d in(-10.6,10.6)]; [rect(-15.6+k*2.2,-31.6,1.2,1.4,S1) for k in range(15)]; c.restore()
    arcde(690,HB+3,1.02)
    # gardens, then the Tower
    rect(490,HB-1,108,9,P2('#1c4a38','#7fb05a')); [rect(x_,HB+.6,18,2.6,P2('#23573f','#98c46a')) for x_ in(494,574)]; treeline(HB+.6,3.0,488,524,3.2,seed=6); treeline(HB+.6,3.0,564,602,3.2,seed=7)
    x=544; y=HB+4; h=72.5; A_,B_,D_=P2('#ffd884','#b08a5e'),P2('#c8883c','#7a5a3c'),P2('#7a4a30','#553d29'); (not DAY) and (rgl(x,y-h*.35,h*.72,(1,.74,.32),.62),rgl(x,y-h*.8,30,(1,.86,.5),.5)); wd=lambda u:h*(.205*(1-u)**2.6+.018+.028*(1-u)); N=70
    for s_ in(-1,1): poly([(x+s_*wd(u),y-h*u) for u in np.linspace(0,1,N)]+[(x+s_*wd(u)*(.52 if u<.19 else .46 if u<.36 else .18 if u<.62 else 0),y-h*u) for u in np.linspace(1,0,N)],hz3(B_,D_,.35) if s_<0 else D_)
    for u0,u1,n in((.0,.17,5),(.19,.345,5),(.365,.965,26)):
        for k in range(n): a_,b_=u0+(u1-u0)*k/n,u0+(u1-u0)*(k+1)/n; f_=.52 if u0<.18 else .46; [ (line([(x+s_*wd(a_),y-h*a_),(x+s_*wd(b_)*(f_ if u0<.36 else -1),y-h*b_)],.42,A_),line([(x+s_*wd(a_)*(f_ if u0<.36 else -1),y-h*a_),(x+s_*wd(b_),y-h*b_)],.42,A_),line([(x+s_*wd(b_),y-h*b_),(x+s_*wd(b_)*(f_ if u0<.36 else -1),y-h*b_)],.3,A_)) for s_ in(-1,1)]
    [line([(x+s_*wd(u)*k_,y-h*u) for u in np.linspace(a_,b_,20)],.55,A_) for s_ in(-1,1) for k_,a_,b_ in((1,0,.98),(.52,0,.18),(.46,.19,.36))]
    for wl,co in((1.7,B_),(.7,A_)): c.move_to(x-wd(0)*.55,y); c.curve_to(x-wd(0)*.44,y-h*.165,x+wd(0)*.44,y-h*.165,x+wd(0)*.55,y); c.set_line_width(wl); c.set_source_rgb(*co); c.stroke()
    for u,t_ in((.175,2.8),(.355,2.3),(.965,1.5)): w=wd(u)*1.18+.6; rect(x-w,y-h*u-t_*.6,2*w,t_,A_); rect(x-w,y-h*u+t_*.10,2*w,t_*.3,D_); [rect(x-w+k*1.3,y-h*u-t_*.3,.45,t_*.5,D_) for k in range(int(2*w/1.3))]
    path((x-1.6,y-h),(x-1.6,y-h-2.4,x+1.6,y-h-2.4,x+1.6,y-h)); fill(A_); line([(x,y-h-1.6),(x,y-h-6)],.55,A_); [rect(x+s_*wd(0)*.77-wd(0)*.27,y-1.4,wd(0)*.54,2.4,S2) for s_ in(-1,1)]
    if not DAY: rgl(x,y-h-1,12,(1,.95,.8),.95); q=random.Random(5); [ (lambda u,k_:(dot(x+k_*wd(u),y-h*u,.42,WHT),q.random()<.25 and rgl(x+k_*wd(u),y-h*u,2.4,(1,.96,.82),.8)))(q.random()**1.2*.97,q.uniform(-1,1)) for _ in range(150)]
    # the Seine and its bridges
    rect(280,HB+3.4,530,2.2,S2); rect(280,HB+3.4,530,.6,S1); water(HB+5.4,92.4,((0,'#2c3064','#8fb4b4'),(1,'#141a40','#5f8f98')),n=420,g=(('#6a5a94','#12163a','#c08a5a'),('#e6f0e8','#4f8088','#ffffff')))
    for x0,x1,n in((300,404,4),(654,772,4)):
        rect(x0,HB+2.6,x1-x0,2.4,S1); rect(x0,HB+4.6,x1-x0,6.6,S2); w=(x1-x0)/n
        for k in range(n): a_=x0+k*w+2; b_=a_+w-4; m_=(a_+b_)/2; path((a_,HB+12),(a_+.6,HB+5.6,b_-.6,HB+5.6,b_,HB+12)); fill(P2('#1c2250','#5f8a92')); c.move_to(a_,HB+12); c.curve_to(a_+.6,HB+5.6,b_-.6,HB+5.6,b_,HB+12); c.set_line_width(.7); c.set_source_rgb(*S1); c.stroke(); dot(b_+2,HB+6.6,1.4,S1); line([(b_+2,HB+2.6),(b_+2,HB-2.4)],.5,P2('#1c1830','#3f4650')); dot(b_+2,HB-2.8,.8,(1,.94,.72)); (not DAY) and (rgl(b_+2,HB-2.8,5,(1,.84,.46),.85),rgl(m_,HB+10,9,(1,.7,.4),.4))
    if not DAY: shimmer([(x_,(1,.80,.42)) for x_ in range(528,562,3)]*3+[(690,(1,.8,.5)),(684,(1,.8,.5)),(696,(1,.8,.5))]+[(r.uniform(290,800),r.choice(LAMP)) for _ in range(50)],HB+6,6)
    c.save(); c.translate(592,88.6); c.scale(.8,.8); (not DAY) and rgl(0,-3,20,(1,.82,.5),.5); path((-24,-3),(20,-3),(25,-4.4),(21,0),(-22,0)); fill(P2('#dcd4ee','#ffffff')); rect(-20,-6.4,37,3.6,(1,.86,.55) if not DAY else rgb('#5a8494')); [rect(-20+k*3.7,-6.4,.6,3.6,P2('#dcd4ee','#ffffff')) for k in range(11)]; rect(-21,-7.2,39,1,P2('#dcd4ee','#ffffff')); rect(-22,-1.6,42,.7,P2('#c8a050','#c89a3a')); c.restore()
    HB=HB0; P=[S1,S2,S3,P2('#1c1a34','#5f5644'),ZN]; IR=P2('#1c1a34','#2f3a44'); GD=P2('#ffd88a','#d8a83a')
    def lamp(x,y,s=1): (not DAY) and rgl(x,y,9*s,(1,.84,.46),.85); poly([(x-1.4*s,y-1.6*s),(x+1.4*s,y-1.6*s),(x+.9*s,y+1.8*s),(x-.9*s,y+1.8*s)],(1,.95,.74)); poly([(x-1.8*s,y-1.6*s),(x,y-3.4*s),(x+1.8*s,y-1.6*s)],IR); line([(x,y+1.8*s),(x,y+5*s)],.5*s,IR)
    def orn(x,t): rect(x-2.6,t-5.8,5.2,5.6,S1); path((x-3.2,t-5.6),(x-3,t-8.6,x+3,t-8.6,x+3.2,t-5.6)); fill(ZN); archp(x,1.5,t-5,t-.4); fill(GL); lamp(x+8.5,t+5.8,.72)
    def draw(l,h,m,t,b,s):
        [line([(l,y0),(h,y0)],.3,S3,.6) for y0 in np.arange(t+4,b,3.4)]; [rect(l-1.6,y0,h-l+3.2,2,S1) for y0 in(t-1,t+22,t+42)]
        for y0,h_ in((t+4,17),(t+26,15)):
            for d in(-9.6,0,9.6): rect(m+d-3,y0,6,h_,S1); rect(m+d-2.1,y0+1,4.2,h_-1,GL); rect(m+d-.25,y0+1,.5,h_-1,S1); rect(m+d-2.1,y0+h_*.5,4.2,.5,S1); poly([(m+d-3.8,y0),(m+d,y0-2.6),(m+d+3.8,y0)],S1); rect(m+d-3.6,y0+h_-3.6,7.2,.6,IR); [rect(m+d-3.4+k*1.1,y0+h_-3.6,.4,3.8,IR) for k in range(7)]; (not DAY) and rgl(m+d,y0+h_/2,9,(1,.72,.36),.4)
        archp(m,8,t+48,b); fill(S1); archp(m,6.4,t+49.6,b); fill(P2('#d88a48','#5f7484')); [lamp(x_,t+52,1.25) for x_ in(l+4,h-4)]
        path((l-1,t-1),(l+1,t-9,l+4,t-14,l+7,t-15.6),(h-7,t-15.6),(h-4,t-14,h-1,t-9,h+1,t-1)); fill(lg(l,0,h,0,(0,ZN,1),(.35,ZN3,1),(.7,ZN,1),(1,ZN2,1))); [line([(l+.4+k*2.2,t-2),(l+6.6+k*(h-l-13)/((h-l)/2.2),t-15)],.2,ZN2,.5) for k in range(int((h-l)/2.2))]; rect(l+6,t-17,h-l-12,1.6,GD); [ (rect(m+d-2.4,t-9.6,4.8,8.4,S1),archp(m+d,1.6,t-8.4,t-1.6),fill(GL),path((m+d-3,t-9.4),(m+d-2.6,t-12,m+d+2.6,t-12,m+d+3,t-9.4)),fill(S1)) for d in(-8.6,0,8.6)]; [ (line([(x_,t-17),(x_,t-22)],.5,GD),dot(x_,t-22,.7,GD)) for x_ in(l+7,h-7)]; rect(m-7,t-19.4,14,2.6,ZN2); [rect(m-6.6+k*1.4,t-20.8,.35,1.8,GD) for k in range(10)]
    stands(facade(P,'arch','slope',orn=orn),gate(P,29,draw),suites(P,lambda x,y:(rect(x-3,y-2.8,6,5.6,S1),rect(x-2.2,y-2.1,4.4,4.2,GL),rect(x-.2,y-2.1,.4,4.2,S1),rect(x-3,y+.9,6,.5,IR))),P2('#1c1a34','#5f5644'),rims(P,lambda x,y:dot(x,y,.8,GD)),bh=14)
elif KIND=='saltlake':
    setz((.80,.88,.95),(.34,.24,.46)); skyglow((.4,.3,.75),(1,.52,.56),.46); ridge([(280,46),(306,33),(318,38),(324,36.5),(338,44),(357,29),(368,35),(374,33.5),(392,44),(415,31),(428,37.5),(434,36),(452,45),(478,32.5),(490,38),(497,36.5),(514,45),(532,39),(548,46),(572,37),(580,39),(601,28.5),(614,35),(621,33.5),(634,42),(658,30),(672,37),(678,35.5),(694,44),(722,31),(736,37),(742,35.5),(758,43),(786,31.5),(811,42)],50,[P2('#434880','#9fb4ce'),P2('#363c6e','#b2c6d8'),P2('#9c8cba','#f5f8fb'),P2('#2a2e62','#7c98bc')],seed=7,rough=1.1,tong=(2,6),shade=.46,spurs=1)
    ridge([(280,60),(300,55),(322,61),(344,56),(368,60),(392,55),(420,61),(446,56),(472,60),(500,56),(530,61),(560,57),(590,61),(616,55),(644,60),(670,56),(700,61),(728,55),(756,60),(784,56),(811,60)],30,[P2('#2f3566','#879fb8'),P2('#2a305c','#9ab2bf'),P2('#2f3566','#879fb8'),P2('#20254e','#6a87a6')],seed=9,rough=.8,shade=.40,spurs=0)
    hills(70.5,1.8,P2('#232a4c','#86a48c'),seed=6,f=1.5)
    mist(42,76,.62); closer(1.4)
    rows(6,CG+CB,[(4,9,6,11,.14)]); rows(9,CG+CB,[(7,14,7,12,.05)],hf=lambda x:.75+.7*math.exp(-((x-596)/46)**2)); c.restore(); closer(1.5,682,614)
    for a_ in((668,14,35,P2('#5a4a68','#d2ae78'),'step',.04,'vert',4),(684,13,32,P2('#33407c','#5f9cbc'),'',.05,'glass',5),(652,13,29,P2('#33407c','#78aecb'),'crown',.06,'glass',6),(700,13,26,P2('#6a4a58','#b8744c'),'pyr',.07,'grid',7),(636,12,22,P2('#6a4a58','#c08c62'),'step',.08,'grid',8),(716,12,20,P2('#33407c','#8abacc'),'slant',.08,'glass',9),(732,12,16,P2('#5a4a68','#ccaa80'),'',.10,'grid',10)): bld(*a_)
    c.restore()
    G1,G2,G3=[P2(a_,b_) for a_,b_ in(('#fff0dc','#fbfaf6'),('#bca8b8','#dad8d4'),('#5f5a86','#9da0a6'))]
    # the granite temple with six spires
    c.save(); c.translate(388-410*.74,(HB+2)*.26); c.scale(.74,.74); x=410; b=HB+2; (not DAY) and rgl(x,b-22,44,(1,.88,.66),.7); rect(x-24,b-17,48,17,G2); rect(x-24,b-17,48,1,G1); [ (archp(x+d,1.1,yy,yy+5.6,.4),fill((1,.86,.56) if not DAY else rgb('#6d7c90'))) for d in np.arange(-15,16,4.3) for yy in(b-14.6,b-7.4)]; [rect(x+d,b-18.6,1,1.8,G1) for d in np.arange(-15,16,2.2)]
    for d,w,h_ in((-21,2.6,33),(21,2.6,33),(-15.6,2.2,27),(15.6,2.2,27),(-18.4,2.8,43),(18.4,2.8,40)):
        y0=b-h_*.62; rect(x+d-w,y0,2*w,b-y0,G2); rect(x+d-w,y0,w*.6,b-y0,G1); rect(x+d+w*.5,y0,w*.5,b-y0,G3,.5); [archp(x+d,.7,yy,yy+3.6,.4) or fill((1,.86,.56) if not DAY else rgb('#6d7c90')) for yy in np.arange(y0+1.6,b-3,5.6)]; rect(x+d-w-.5,y0-1,2*w+1,1.3,G1); [poly([(x+d+e-.45,y0-1),(x+d+e,y0-4),(x+d+e+.45,y0-1)],G1) for e in(-w,w)]; poly([(x+d-w*.8,y0-1),(x+d,b-h_),(x+d+w*.8,y0-1)],G2); poly([(x+d,b-h_),(x+d+w*.8,y0-1),(x+d+.2,y0-1)],G3); line([(x+d,b-h_),(x+d,b-h_-1.6)],.35,P2('#ffe08a','#d8b048'))
    dot(x-18.4,b-45.4,.8,P2('#ffe08a','#e8c04a')); line([(x-18.4,b-44.8),(x-18.4,b-43)],.7,P2('#ffe08a','#e8c04a')); c.restore()
    # the Capitol on its rise, the mountains right behind it
    c.save(); c.translate(-76,0)
    path((488,HB+4),(508,HB-2.4,526,HB-3,544,HB-3),(562,HB-3,580,HB-2.4,600,HB+4)); fill(P2('#1c4a3c','#72b058')); capitol(544,HB-2.4,.80,False,33,M=[G1,G2,G3]); poly([(540,HB-2.4),(548,HB-2.4),(552,HB+4),(536,HB+4)],G2); [line([(540-4*u,HB-2.4+6.4*u),(548+4*u,HB-2.4+6.4*u)],.3,G3,.6) for u in np.arange(.15,1,.15)]
    GT_=[P2('#143632','#3f7f46'),P2('#5a3a4a','#d8a8b4'),P2('#1a433a','#5b984e')]; treeline(HB+1,2.2,486,535,3.4,seed=6,cols=GT_); treeline(HB+1,2.2,553,604,3.4,seed=7,cols=GT_); c.restore()
    # the salt flats and the lake
    rect(280,HB+4,530,10,P2('#4a4470','#e8e2d6')); water(HB+5.6,92,((0,'#3a3a78','#a4cfe0'),(1,'#1a1c4a','#6aa8c8')),n=420,g=(('#8a6ab0','#14163c','#d88aa0'),('#f4fafa','#5a9abc','#ffffff'))); [path((x_,HB+5.6),(x_+w*.3,HB+4.8,x_+w*.7,HB+7,x_+w,HB+5.6)) or fill(P2('#8a80b0','#f6f2ea')) for x_,w in((286,60),(380,50),(640,70),(740,60))]
    if not DAY: shimmer([(x_,(1,.90,.72)) for x_ in(456,462,468,474,480,378,388,398,590,606,622,640)]*3+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(34)]+[(r.uniform(300,790),(1,.62,.66)) for _ in range(30)],HB+6.4,6)
    sailb(350,90.4,.6); sailb(740,90.2,.62,-1); sailb(470,89.8,.4); pines(HB+6,284,322,5,12,seed=4); pines(HB+6,768,806,5,12,seed=5)
    P=[P2(a_,b_) for a_,b_ in(('#f4e6e0','#f6f5f1'),('#8a80a0','#c4c4c4'),('#4a4670','#8a8e94'),('#1e1e3c','#4a4d54'),('#5a8a8c','#6fa08f'))]; CU,CU2=P2('#e08a5a','#c07a48'),P2('#7a4040','#7f4a2c')
    def draw(l,h,m,t,b,s):
        q=random.Random(4); [rect(l+k*(h-l)/5+(2.6 if (i%2) else 0),t+i*4.6,.3,4.6,P[2],.7) for i in range(int((b-t)/4.6)+1) for k in range(1,5)]; [line([(l,t+i*4.6),(h,t+i*4.6)],.3,P[2],.7) for i in range(int((b-t)/4.6)+1)]
        [rect(l-1.6,y0,h-l+3.2,2,P[0]) or rect(l-1.6,y0+2,h-l+3.2,.8,CU) for y0 in(t-1,t+30,t+48)]
        for d in(-8.2,8.2): archp(m+d,5.2,t+4,t+30,.5); fill(P[0]); archp(m+d,3.9,t+6,t+30,.5); fill((1,.82,.52) if not DAY else rgb('#66809a')); rect(m+d-.3,t+6,.6,24,P[0]); [rect(m+d-3.9,yy,7.8,.5,P[0]) for yy in(t+15,t+22)]; (not DAY) and rgl(m+d,t+18,14,(1,.74,.44),.45)
        [ (rect(m+d-2.8,t+35,5.6,11.6,P[0]),rect(m+d-2,t+36,4,10.6,(1,.82,.52) if not DAY else rgb('#66809a')),rect(m+d-.25,t+36,.5,10.6,P[0])) for d in(-9.6,0,9.6)]; archp(m,7.4,t+53,b,.4); fill(P[0]); archp(m,5.8,t+55,b,.4); fill(P2('#d88a58','#5a6d80'))
        for x_,w,hh in((l+3,3.4,17),(h-3,3.4,17),(m,5.4,24)): rect(x_-w,t-6,2*w,6,P[1]); rect(x_-w,t-6,w*.6,6,P[0]); rect(x_-w-.7,t-7,2*w+1.4,1.5,P[0]); poly([(x_-w*.95,t-7),(x_,t-hh),(x_+w*.95,t-7)],CU); poly([(x_,t-hh),(x_+w*.95,t-7),(x_+w*.2,t-7)],CU2); line([(x_,t-hh+.4),(x_,t-hh-3)],.45,CU); (not DAY) and rgl(x_,t-10,9,(1,.6,.4),.4)
    stands(facade(P,'point','crenel',orn=lambda x,t:(poly([(x+6.4,t-3.4),(x+8.5,t-10),(x+10.6,t-3.4)],CU),poly([(x+8.5,t-10),(x+10.6,t-3.4),(x+8.9,t-3.4)],CU2))),gate(P,27,draw),suites(P,lambda x,y:(poly([(x-3.4,y+3.2),(x,y-3.8),(x+3.4,y+3.2)],CU),poly([(x-1.8,y+3.2),(x,y-.6),(x+1.8,y+3.2)],P[0]))),P2('#1e1e3c','#54575e'),rims(P),bh=14)
elif KIND=='toronto':
    setz((.82,.90,.95),(.20,.26,.48)); skyglow((.25,.35,.85),(.95,.50,.50),.44); RD=(1,.22,.26) if not DAY else rgb('#d03a3a')
    if DAY: [cloud(*k) for k in((330,40,.95),(440,30,1.0),(700,34,1.05),(786,46,.8))]
    GT=['#8fbcd4','#a8cbdb','#7aa8c4','#bcd6e0','#94b8c8','#d2dfe2'] if DAY else ['#2a3f7c','#31468a','#26376e','#364a88','#2c3c74','#40508c']
    rows(6,GT,[(6,15,6,11,.42)],wins=('glass','grid')); rows(9,GT,[(14,28,6.6,10.6,.18)],hf=lambda x:.62+.95*math.exp(-((x-604)/72)**2)+.35*math.exp(-((x-450)/50)**2),wins=('glass','glass','vert'),tops=('','','slant','slantr','round','crown'))
    for a_ in((596,13,58,P2('#e6ecff','#f2f4f2'),'',.02,'vert',4),(612,13,51,P2('#7a3a4a','#a85a48'),'step',.04,'vert',5),(628,13,47,P2('#c89a4a','#d8b060'),'crown',.05,'glass',6),(580,12,46,P2('#1a2140','#3a4652'),'',.05,'glass',7),(566,12,41,P2('#1a2140','#44525e'),'',.06,'glass',8),(644,12,40,P2('#2c4a8a','#7ab0cc'),'slantr',.06,'glass',9),(660,12,33,P2('#36508c','#a4cad8'),'round',.08,'glass',10),(478,12,33,P2('#2c4a8a','#8cbcd2'),'slant',.08,'glass',11),(464,12,28,P2('#36508c','#b0d0dc'),'',.08,'glass',12),(492,12,37,P2('#36508c','#9cc6d8'),'slantr',.07,'glass',13),(450,12,24,P2('#40508c','#c4d8de'),'round',.10,'glass',14)): bld(*a_)
    (not DAY) and [neon([(x_-w/2,HB-h_+1),(x_+w/2,HB-h_+1)],.5,co) for x_,w,h_,co in((596,13,58,(.6,.8,1)),(628,13,45,(1,.8,.4)),(492,12,35,(.4,1,.8)))]
    # the white-roofed dome by the foot of the Tower
    x=566-62; path((x-20,HB+1),(x-19,HB-9,x-9,HB-14.6,x,HB-14.8),(x+9,HB-14.6,x+19,HB-9,x+20,HB+1)); fill(lg(x-20,0,x+20,0,(0,P2('#8f9ccc','#d8e0e4'),1),(.35,P2('#e6ecff','#ffffff'),1),(1,P2('#5a6aa4','#a8b6be'),1))); [ (c.move_to(x+u*19.6,HB-2),c.curve_to(x+u*18,HB-9.4,x+u*9,HB-14,x+u*1,HB-14.8),c.set_line_width(.35),c.set_source_rgba(*P2('#4a5a94','#8a99a2'),.8),c.stroke()) for u in(-.7,-.36,0,.36,.7)]; rect(x-20.6,HB-3,41.2,4.4,P2('#6a7ab0','#c4ced2')); [rect(x-19+k*2.6,HB-2,1.5,2.4,(1,.86,.55) if not DAY else rgb('#5a7488')) for k in range(15)]
    # the Tower
    x=538; b=HB+1; H_=79; T1,T2,T3=P2('#e6eaff','#eef0ee'),P2('#8f9ad0','#c4c8c8'),P2('#454f90','#8a9298'); (not DAY) and (rgl(x,b-54,44,RD,.42),rgl(x,b-30,30,RD,.25)); wd=lambda u:1.05+4.6*(1-u)**2.1
    for s_,co in((-1,T1),(1,T3)): poly([(x+s_*wd(u),b-52*u) for u in np.linspace(0,1,40)]+[(x+s_*.5,b-52),(x+s_*.5,b)],co)
    rect(x-.9,b-52,1.8,52,T2); line([(x-.9,b-52),(x-.9,b)],.25,WHT,.7); (not DAY) and [line([(x+d*.5,b-51),(x+d*1.6,b)],.55,RD,.75) for d in(-1,1)]
    py=b-52; path((x-1.6,py+2.6),(x-3,py+1,x-6,py-.2,x-7.4,py-1.4),(x+7.4,py-1.4),(x+6,py-.2,x+3,py+1,x+1.6,py+2.6)); fill(T3); oval(x,py-1.6,8.2,1.7,T1 if DAY else hz3(T1,RD,.35)); rect(x-7.6,py-5.4,15.2,3.6,(1,.88,.60) if not DAY else rgb('#4f6a80')); [rect(x-7.6+k*1.52,py-5.4,.4,3.6,T1) for k in range(11)]; rect(x-8,py-6,16,.9,RD if not DAY else T1); path((x-7,py-6),(x-6,py-8,x-3,py-8.6,x-2,py-9.2),(x+2,py-9.2),(x+3,py-8.6,x+6,py-8,x+7,py-6)); fill(lg(x-7,0,x+7,0,(0,T2,1),(.35,T1,1),(1,T3,1)))
    rect(x-1.3,py-17,2.6,8,T2); rect(x-1.3,py-17,1,8,T1); path((x-2.2,py-16.6),(x-2.8,py-18.4,x+2.8,py-18.4,x+2.2,py-16.6)); fill(T1); poly([(x-.9,py-18),(x+.9,py-18),(x+.16,py-28.4),(x-.16,py-28.4)],T1 if DAY else hz3(T1,RD,.4)); [rect(x-.7,yy,1.4,1.3,RD) for yy in(py-20,py-23.6)]; (not DAY) and ([ (dot(x,yy,.8,RD),rgl(x,yy,8,RD,.8)) for yy in(py-28.6,py-18)],[dot(x+d,py-5.7,.5,(1,.7,.7)) for d in np.arange(-7.6,8,1.9)])
    # islands, the ferry and the open lake
    treeline(HB+1.6,2.5,284,452,2.9,seed=5); treeline(HB+1.6,2.5,676,806,2.9,seed=6); rect(452,HB+1,226,2,P2('#5a6490','#c8ccc4')); (not DAY) and glowdots([(x_,HB+.6) for x_ in range(456,676,11)],3.2,.65)
    water(HB+3,92,((0,'#26407c','#6fb8dc'),(.5,'#182c5c','#2f8cc0'),(1,'#0e1a40','#1f78b0')),n=760,g=(('#4a6ab4','#0c1636','#b05a7a'),('#d8f0fa','#1c6a9c','#ffffff','#5ab4dc')))
    if not DAY: shimmer([(x_,RD) for x_ in(532,535,538,541,544)]*4+[(x_,(.8,.9,1)) for x_ in(590,596,602)]*2+[(r.uniform(440,690),r.choice(LAMP)) for _ in range(80)],HB+3.6,8)
    def fery(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); W1,W2=P2('#e6e6fa','#ffffff'),P2('#a4a4cc','#d6dcde'); GL=(1,.86,.55) if not DAY else rgb('#4a7490'); (not DAY) and rgl(0,-5,24,(1,.8,.5),.5); path((-20,-3.6),(20,-3.6),(18,0),(-18,0)); fill(P2('#2a2f5c','#2f3f4c')); rect(-19,-2.4,38,.8,RD); rect(-16.6,-7.6,33.2,4,W1); [rect(-15.4+k*2.6,-6.6,1.7,1.7,GL) for k in range(12)]; rect(-14,-11,28,3.4,W2); [rect(-13+k*2.6,-10.2,1.7,1.5,GL) for k in range(10)]; rect(-14.8,-11.7,29.6,.9,W1); rect(-3,-14.8,6,3.2,W1); rect(-2.4,-14.2,4.8,1.4,GL); rect(4.6,-17,2.4,5.4,RD); rect(4.6,-17,2.4,1,P2('#14182c','#22282e')); c.restore()
    fery(628,91,.80); [sailb(x_,y_,s_,m_) for x_,y_,s_,m_ in((330,90.4,.72,1),(396,88,.46,-1),(470,90.6,.62,1),(566,88.4,.42,1),(704,89.4,.56,-1),(760,90.6,.74,1))]
    P=[P2(a_,b_) for a_,b_ in(('#e6ecff','#ffffff'),('#5a6ea8','#b0c4d0'),('#33447c','#7c96a6'),('#121c3e','#33505f'),('#c03040','#c8302f'))]
    ML=[(0,-1),(.16,-.62),(.42,-.74),(.34,-.24),(.60,-.50),(.66,-.34),(.98,-.38),(.84,-.10),(.94,0),(.42,.40),(.46,.54),(.06,.48),(.06,.95),(-.06,.95),(-.06,.48),(-.46,.54),(-.42,.40),(-.94,0),(-.84,-.10),(-.98,-.38),(-.66,-.34),(-.60,-.50),(-.34,-.24),(-.42,-.74),(-.16,-.62)]
    def leaf(x,y,s,co): poly([(x+a_*s,y+b_*s) for a_,b_ in ML],co)
    def draw(l,h,m,t,b,s):
        rect(l,t,h-l,b-t,P2('#26386e','#7fb0c8')); [rect(l,yy,h-l,.6,P[0],.75) for yy in np.arange(t+3,b,4.2)]; [rect(x_,t,.6,b-t,P[0],.75) for x_ in np.linspace(l,h,8)]
        if not DAY: [r.random()<.62 and rect(x_+.8,yy+.9,3.6,2.9,WN(r),r.uniform(.4,.9)) for x_ in np.linspace(l,h,8)[:-1] for yy in np.arange(t+3,b-4,4.2)]
        else: c.rectangle(l,t,h-l,b-t); fill(lg(l,t,h,b,(0,WHT,.45),(.4,WHT,.04),(.6,WHT,.24),(1,WHT,0)))
        [rect(x_,t-10,3.4,b-t+10,P[0]) or rect(x_+2.4,t-10,1,b-t+10,P[2]) for x_ in(l-1,h-2.4)]; rect(l-1.6,t-1,h-l+3.2,2.6,P[4]); rect(l-1.6,t+36,h-l+3.2,2,P[4]); rect(m-11,t+7,22,24,P[0]); rect(m-11,t+7,22,1,P[4]); rect(m-11,t+30,22,1,P[4]); leaf(m,t+19.4,9.6,P[4]); (not DAY) and rgl(m,t+19,20,(1,.8,.8),.4)
        poly([(l-3,t-10),(h+3,t-15),(h+3,t-12),(l-3,t-7)] if s>0 else [(l-3,t-15),(h+3,t-10),(h+3,t-7),(l-3,t-12)],P[0]); archp(m,6.6,b-15,b); fill(P[0]); archp(m,5.2,b-13.6,b); fill(P2('#d88a68','#3f5f70'))
        (not DAY) and [ (dot(x_,t-12,.8,RD),rgl(x_,t-12,6,RD,.8)) for x_ in(l,h)]
    stands(facade(P,'glass','canopy',glow=(.8,.88,1),orn=lambda x,t:leaf(x,t+1,2.3,P[4])),gate(P,28,draw),suites(P,lambda x,y:leaf(x,y,3.4,P[4] if int(x/8.5)%2 else P[0])),P2('#121c3e','#33505f'),rims(P,lambda x,y:leaf(x,y,1.3,P[4])),bh=13)
elif KIND=='moscow':
    setz((.86,.89,.94),(.24,.24,.46)); skyglow((.25,.3,.85),(.75,.50,.70),.40); SN=WHT if DAY else (.74,.80,.98)
    R1,R2,R3=P2('#e0685a','#c8564a'),P2('#9c3440','#a63a34'),P2('#54183a','#6d2220'); W1,W2=P2('#fff0dc','#fffaf0'),P2('#b8a0b4','#ddd4c8'); GD1,GD2,GD3=P2('#ffe48a','#ffe27a'),P2('#e8ac3c','#e8b83a'),P2('#8a5424','#a87c1c'); GN1,GN2,GN3=P2('#5fb48c','#4f9c74'),P2('#2f7a68','#2f7a56'),P2('#143c44','#1c5038'); GL=(1,.84,.50) if not DAY else rgb('#4f5f74'); RS=P2('#ff4a4a','#d8262c')
    rows(6,CB+CG,[(4,10,7,12,.50)],tops=('','','crown','step'))
    # the wedding-cake skyscraper, far off
    x=404; b=HB; w1,w2,w3=[hz3(k,HAZE,.22) for k in(P2('#f4d8b8','#efe2c8'),P2('#a4849c','#cdbca0'),P2('#5f4a7c','#988870'))]; (not DAY) and rgl(x,b-26,38,(1,.82,.56),.5)
    for w,h0,h1 in((27,0,15),(18.6,15,25),(10.8,25,39),(7.4,39,45)):
        rect(x-w,b-h1,2*w,h1-h0,w2); rect(x+w*.4,b-h1,w*.6,h1-h0,w3,.6); [rect(x-w+.9+k*2.1,b-h1,.8,h1-h0,w1) for k in range(int(2*w/2.1))]; (not DAY) and [r.random()<.55 and rect(x-w+2+k*2.1,yy,.8,1.2,WN(r),.85) for k in range(int(2*w/2.1)-1) for yy in np.arange(b-h1+1.6,b-h0-1,2.3)]; rect(x-w-.6,b-h1-.9,2*w+1.2,1.2,w1); [poly([(x+d-.9,b-h1-.9),(x+d,b-h1-5),(x+d+.9,b-h1-.9)],w1) for d in(-w+1,w-1)]
    poly([(x-4,b-45),(x-1.4,b-55),(x+1.4,b-55),(x+4,b-45)],w2); poly([(x-.9,b-55),(x,b-66),(x+.9,b-55)],hz3(GD2,HAZE,.1)); star(x,b-66.6,1.9,RS)
    def onion(x,y,w,draw_,h=1.0,dr=None):   # an onion dome standing on y; draw_ paints the pattern inside its outline
        c.save(); P_=lambda:(c.move_to(x-w*.62,y),c.curve_to(x-w*1.25,y-w*.55*h,x-w*1.10,y-w*1.35*h,x-w*.42,y-w*1.95*h),c.curve_to(x-w*.16,y-w*2.2*h,x-w*.06,y-w*2.45*h,x,y-w*2.8*h),c.curve_to(x+w*.06,y-w*2.45*h,x+w*.16,y-w*2.2*h,x+w*.42,y-w*1.95*h),c.curve_to(x+w*1.10,y-w*1.35*h,x+w*1.25,y-w*.55*h,x+w*.62,y),c.close_path()); P_(); c.clip(); draw_(x,y,w,h); c.rectangle(x-w*1.3,y-w*3*h,w*2.6,w*3*h); fill(lg(x-w,0,x+w,0,(0,(0,0,0),.10),(.30,WHT,.30),(.55,WHT,0),(1,(0,0,0),.40))); c.restore(); P_(); c.set_line_width(.3); c.set_source_rgba(.1,.05,.12,.5); c.stroke(); yy=y-w*2.76*h; line([(x,yy),(x,yy-w*.95)],.5,GD2); line([(x-w*.24,yy-w*.66),(x+w*.24,yy-w*.66)],.42,GD2); dot(x,yy-w*.05,w*.09+.2,GD1)
    def solid(a_): return lambda x,y,w,h:rect(x-w*1.3,y-w*3*h,w*2.6,w*3*h,a_)
    def swirl(cols,n=9,tw=1.6):
        def f(x,y,w,h):
            for k in range(-n*2,n*2): p=[(x+w*1.3*(k+d)/n*2+tw*w*u,y-w*3*h*u) for d,us in((0,(0,1)),(1,(1,0))) for u in us]; poly(p,cols[k%len(cols)])
        return f
    def stripes(cols,n=10):
        def f(x,y,w,h):
            for k in range(n): u0,u1=-1+2*k/n,-1+2*(k+1)/n; c.move_to(x,y-w*2.8*h); c.curve_to(x+u0*w*1.7,y-w*1.9*h,x+u0*w*1.7,y-w*.6*h,x+u0*w*.7,y); c.line_to(x+u1*w*.7,y); c.curve_to(x+u1*w*1.7,y-w*.6*h,x+u1*w*1.7,y-w*1.9*h,x,y-w*2.8*h); c.close_path(); fill(cols[k%len(cols)])
        return f
    def studs(a_,b_):
        def f(x,y,w,h):
            rect(x-w*1.3,y-w*3*h,w*2.6,w*3*h,a_)
            for i in range(11):
                for k in range(-5,6): xx=x+(k+(i%2)*.5)*w*.34; yy=y-i*w*.27*h; poly([(xx-w*.15,yy),(xx,yy-w*.17*h),(xx+w*.15,yy),(xx,yy+w*.17*h)],b_); poly([(xx-w*.15,yy),(xx,yy-w*.17*h),(xx,yy+w*.17*h)],hz3(b_,WHT,.35))
        return f
    def zig(a_,b_):
        def f(x,y,w,h):
            rect(x-w*1.3,y-w*3*h,w*2.6,w*3*h,a_)
            for i in range(9): yy=y-i*w*.36*h; line([(x+(k*.22)*w,yy-(w*.17*h if k%2 else 0)) for k in range(-6,7)],w*.12,b_)
        return f
    # golden cathedrals inside the walls
    def cath(x,y,s,n=5):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-14,34,(1,.84,.5),.65); rect(-13,-13,26,13,W1); rect(6,-13,7,13,W2); [ (archp(d,1.3,-10,-1),fill(W2),archp(d,.6,-8.6,-3),fill(GL)) for d in(-9.6,-3.2,3.2,9.6)]; [ (c.arc(d,-13,3.1,math.pi,0),c.close_path(),fill(W1)) for d in(-9.6,-3.2,3.2,9.6)]; rect(-13,-13.4,26,.6,W2)
        for d,w,yb in((-9,2.5,-15),(9,2.5,-15),(-5,2.4,-14),(5,2.4,-14),(0,3.7,-14)): hh=7 if d else 8.6; rect(d-w*.62,yb-hh,w*1.24,hh+2,W1); rect(d+w*.2,yb-hh,w*.42,hh+2,W2); [rect(d+e,yb-hh+1.4,.5,hh-2,GL) for e in(-w*.3,w*.18)]; onion(d,yb-hh,w,solid(GD2))
        c.restore()
    cath(690,HB-5,1.0); cath(728,HB-4,.80); cath(460,HB-4,.72)
    x=662; b=HB-4; (not DAY) and rgl(x,b-36,24,(1,.86,.5),.6); rect(x-5.4,b-24,10.8,24,W1); rect(x+2,b-24,3.4,24,W2); [archp(x+d,1,b-21,b-12) or fill(GL) for d in(-2.8,.4)]; rect(x-6,b-25,12,1.4,W1); rect(x-4.2,b-39,8.4,14,W1); rect(x+1.4,b-39,2.8,14,W2); [archp(x+d,.9,b-36,b-28) or fill(GL) for d in(-2.2,.3)]; rect(x-4.8,b-40,9.6,1.3,W1); rect(x-2.9,b-43,5.8,3.2,W1); onion(x,b-43,4.0,solid(GD2),.92)
    # the red wall and its towers
    wy=HB-8.6; rect(284,wy,524,13,R2); bricks(284,808,wy,HB+4,R3,1.4,3.4,.4)
    for x_ in np.arange(285,806,3.6): poly([(x_,wy),(x_,wy-3),(x_+.6,wy-3.8),(x_+1.2,wy-3),(x_+1.8,wy-3.8),(x_+2.4,wy-3),(x_+2.4,wy)],R2); rect(x_,wy-.3,2.4,.4,R1); rect(x_,wy-3.9 if 0 else wy-3.6,2.2,.5,SN,.85)
    def ktow(x,y,s,h=1,clock=False,round_=False):   # a wall tower under a green tent roof with a red star
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-24*h,32,(1,.66,.40),.5); w=7; H0=22*h
        rect(-w,-H0,2*w,H0,R2); rect(-w,-H0,2.2,H0,R1); rect(w-3,-H0,3,H0,R3,.7); [ (archp(d,1,yy,yy+5),fill(W1),archp(d,.55,yy+.7,yy+5),fill(GL)) for d in(-3,3) for yy in np.arange(-H0+3,-6,8)]; rect(-w-.6,-H0-1,2*w+1.2,1.7,W1); [poly([(d-.8,-H0-1),(d-.8,-H0-3.4),(d,-H0-4.4),(d+.8,-H0-3.4),(d+.8,-H0-1)],R1) for d in np.arange(-6.4,6.8,2.5)]
        y1=-H0-1
        if clock: rect(-5.4,y1-12,10.8,12,R2); rect(-5.4,y1-12,1.6,12,W1); rect(3.8,y1-12,1.6,12,W2); [poly([(d-.5,y1),(d,y1-4),(d+.5,y1)],W1) for d in(-6.2,6.2)]; clockf(0,y1-6,3.7,face=rgb('#14141e') if DAY else (.10,.09,.16)); [line([(math.sin(k*math.pi/6)*3.2,y1-6-math.cos(k*math.pi/6)*3.2),(math.sin(k*math.pi/6)*2.4,y1-6-math.cos(k*math.pi/6)*2.4)],.4,GD1) for k in range(12)]; line([(0,y1-6),(0,y1-8.6)],.5,GD1); line([(0,y1-6),(-1.7,y1-5.2)],.6,GD1); rect(-6,y1-13,12,1.4,W1); y1-=13; rect(-3.6,y1-5,7.2,5,R2); [archp(d,.9,y1-4.2,y1) or fill(GL) for d in(-1.8,1.8)]; rect(-4.1,y1-5.8,8.2,1,W1); y1-=5.8; w=4.2
        else: w=6
        ht=17*h if not clock else 17; poly([(-w,y1),(-.7,y1-ht),(.7,y1-ht),(w,y1)],GN2); poly([(-w,y1),(-.7,y1-ht),(-w*.35,y1)],GN1); poly([(.7,y1-ht),(w,y1),(w*.35,y1)],GN3); [line([(-w+(w-.7)*u,y1-ht*u),(w-(w-.7)*u,y1-ht*u)],.25,GN3,.8) for u in np.arange(.12,1,.12)]; line([(-w,y1),(-.7,y1-ht)],.7,SN,.75); line([(0,y1-ht),(0,y1-ht-2)],.6,GD2); star(0,y1-ht-4,2.6,RS); (not DAY) and rgl(0,y1-ht-4,9,(1,.25,.28),.95); c.restore()
    ktow(316,HB+4,.96); ktow(364,HB+4,.84,.8); ktow(434,HB+4,.96,1.05); ktow(764,HB+4,1.0,1.08); ktow(794,HB+4,.8,.8); ktow(716,HB+4,.8,.8)
    ktow(620,HB+4,1.04,1.02,True)
    # Saint Basil's
    x=532; b=HB+6; (not DAY) and rgl(x,b-38,62,(1,.74,.46),.62); BL1,BL2,YL,GR_,RD_,OR,TQ=P2('#4a7ae0','#2f6fc0'),P2('#e8ecff','#ffffff'),P2('#ffd25a','#f0c03a'),P2('#3f9c6a','#2f8a4c'),P2('#e8504a','#c8342f'),P2('#f08a3a','#e07a2a'),P2('#3fb4b4','#2f9c9c')
    rect(x-41,b-12,82,12,W1); rect(x-41,b-12,82,1,RD_); [ (archp(x+d,2.3,b-9.4,b),fill(R2),archp(x+d,1.5,b-8,b),fill(P2('#5a2a3a','#6d4a40'))) for d in np.arange(-37.6,38,5.8)]; rect(x-41,b-2.4,82,1,R1)
    def drum(d,w,yb,h_,pat,k=1.0,tier=True):
        xx=x+d; rect(xx-w,yb-h_,2*w,h_,R2); rect(xx-w,yb-h_,w*.5,h_,R1); rect(xx+w*.5,yb-h_,w*.5,h_,R3,.7); [rect(xx-w,yy,2*w,.6,W1) for yy in np.arange(yb-h_+3.4,yb,4.6)]
        if tier: [poly([(xx+e*w*.72-w*.34,yb-h_+.4),(xx+e*w*.72,yb-h_-w*.62),(xx+e*w*.72+w*.34,yb-h_+.4)],[GR_,W1,GR_][e+1]) or line([(xx+e*w*.72-w*.34,yb-h_+.4),(xx+e*w*.72,yb-h_-w*.62),(xx+e*w*.72+w*.34,yb-h_+.4)],.35,W1) for e in(-1,0,1)]
        nw=w*.62; y2=yb-h_-w*.3; rect(xx-nw,y2-w*1.05,2*nw,w*1.1,W1); rect(xx+nw*.3,y2-w*1.05,nw*.7,w*1.1,W2); [archp(xx+e*nw*.6,nw*.20,y2-w*.9,y2) or fill(GL if not DAY else R2) for e in(-1,0,1)]; rect(xx-nw-.4,y2-w*1.05-.7,2*nw+.8,.9,RD_); onion(xx,y2-w*1.05-.6,w*.96*k,pat)
    drum(-33,5.0,b-11,11,studs(GR_,YL)); drum(33,5.0,b-11,12,stripes([OR,GR_,YL,GR_],12)); drum(-17,4.6,b-12,23,swirl([BL1,BL2],8)); drum(17,4.6,b-12,24,zig(TQ,RD_)); 
    # the tall middle tower with its tent roof
    rect(x-7,b-34,14,24,R2); rect(x-7,b-34,3.4,24,R1); rect(x+3.4,b-34,3.6,24,R3,.7); [rect(x-7,yy,14,.7,W1) for yy in(b-33,b-27,b-21,b-15)]; [ (archp(x+d,1.2,b-26,b-21.4),fill(W1),archp(x+d,.7,b-25.2,b-21.4),fill(GL)) for d in(-3.6,0,3.6)]
    for k,(w,yy) in enumerate(((7.6,b-34),(6.4,b-37))): [ (c.arc(x+e*w*.62,yy,w*.36,math.pi,0),c.close_path(),fill([GR_,W1][k%2]),c.arc(x+e*w*.62,yy,w*.22,math.pi,0),c.close_path(),fill(RD_)) for e in(-1,0,1)]
    poly([(x-6,b-37),(x-1.3,b-62),(x+1.3,b-62),(x+6,b-37)],R2); poly([(x-6,b-37),(x-1.3,b-62),(x-2,b-37)],R1); poly([(x+1.3,b-62),(x+6,b-37),(x+2,b-37)],R3); [ (line([(x-6+4.7*u,b-37-25*u),(x,b-37-25*u-2.2),(x+6-4.7*u,b-37-25*u)],.7,[W1,YL,GR_][i%3])) for i,u in enumerate(np.arange(.06,.94,.13))]; rect(x-1.6,b-64.6,3.2,3,W1); onion(x,b-64.4,2.5,solid(GD2),.95)
    drum(-26,5.8,b-6,17,swirl([RD_,GR_,BL2],7,-1.4),1.04); drum(26,5.8,b-6,18,studs(RD_,GR_),1.04); drum(-8.6,5.2,b-6,16,stripes([GR_,YL],14)); drum(9,5.2,b-6,16,swirl([YL,BL1],7,1.5))
    # the square, dusted with snow
    rect(280,b-.4,530,10,P2('#4a4a80','#e6e9ef')); [rect(r.uniform(282,800),b+r.random()*7,r.uniform(5,18),.45,P2(r.choice(['#6a6aa4','#8a8ac0']),r.choice(['#cfd6e2','#ffffff'])),.7) for _ in range(120)]; [oval(x_,b+.4,w,1.7,SN) for x_,w in((310,26),(380,30),(454,22),(610,24),(680,28),(760,30))]
    pines(b+1,284,306,6,11,seed=3); pines(b+1,784,806,6,11,seed=4); (not DAY) and glowdots([(x_,b-6) for x_ in(330,380,448,474,596,652,700,748)],5,.85); [line([(x_,b-5.6),(x_,b+1)],.5,P2('#1c1430','#33383c')) for x_ in(330,380,448,474,596,652,700,748)]
    P=[W1,R2,R3,P2('#200f1a','#4a1c18'),GN2]
    def orn(x,t): [poly([(x+d-1.3,t-.4),(x+d-1.3,t-3.4),(x+d-.65,t-4.6),(x+d,t-3.4),(x+d+.65,t-4.6),(x+d+1.3,t-3.4),(x+d+1.3,t-.4)],R2) or rect(x+d-1.3,t-.9,2.6,.5,W1) for d in np.arange(0,17,4.25)]; [oval(x+d,t-4.3,1.2,.5,SN,.9) for d in np.arange(0,17,4.25)]
    def draw(l,h,m,t,b,s):
        [rect(x_,t,2.6,b-t,W1) for x_ in(l,h-2.6)]; [rect(l-1.6,y0,h-l+3.2,2,W1) for y0 in(t-1,t+24,t+46)]; [ (archp(m+d,3.6,t+5,t+23.4),fill(W1),archp(m+d,2.6,t+6.4,t+23.4),fill(GL),rect(m+d-.25,t+6.4,.5,17,W1),(not DAY) and rgl(m+d,t+15,11,(1,.7,.36),.45)) for d in(-7.4,7.4)]
        clockf(m,t+35,7.2,face=rgb('#16161f') if DAY else (.10,.08,.16)); [line([(m+math.sin(k*math.pi/6)*6.4,t+35-math.cos(k*math.pi/6)*6.4),(m+math.sin(k*math.pi/6)*4.8,t+35-math.cos(k*math.pi/6)*4.8)],.8,GD1) for k in range(12)]; line([(m,t+35),(m,t+29.6)],.9,GD1); line([(m,t+35),(m-3.4,t+36.8)],1.1,GD1); archp(m,7,t+51,b); fill(W1); archp(m,5.4,t+52.6,b); fill(P2('#d87a40','#4a3a3a'))
        [poly([(x_-1.5,t-1),(x_-1.5,t-5),(x_-.75,t-6.6),(x_,t-5),(x_+.75,t-6.6),(x_+1.5,t-5),(x_+1.5,t-1)],R1) for x_ in np.linspace(l+1,h-1,8)]; w=11; poly([(m-w,t-2),(m-1.4,t-24),(m+1.4,t-24),(m+w,t-2)],GN2); poly([(m-w,t-2),(m-1.4,t-24),(m-w*.35,t-2)],GN1); poly([(m+1.4,t-24),(m+w,t-2),(m+w*.35,t-2)],GN3); [line([(m-w+(w-1.4)*u,t-2-22*u),(m+w-(w-1.4)*u,t-2-22*u)],.35,GN3,.8) for u in np.arange(.1,1,.11)]; line([(m-w,t-2),(m-1.4,t-24)],1.0,SN,.8); [ (poly([(m+d-1.7,t-7),(m+d,t-11),(m+d+1.7,t-7)],W1),rect(m+d-1,t-7.6,2,3,GL)) for d in(-3.6,3.6)]; star(m,t-26.4,3.4,RS); (not DAY) and rgl(m,t-26,13,(1,.25,.28),.95)
    stands(facade(P,'arch','none',brick=1,orn=orn),gate(P,32,draw,brick=1),suites(P,lambda x,y:(star(x,y,2.6,GD2)),brick=True),P2('#200f1a','#4a2a26'),rims(P,lambda x,y:oval(x,y-1.4,3.4,.7,SN,.85)),bh=13)
