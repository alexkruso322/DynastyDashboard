# Draws Island, Dome, Summit and Coliseum with the same pieces as draw.py and draw2.py. usage: python3 draw3.py <folder> <night|day> <island|dome|summit|coliseum>. Original artwork.
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); src=open(HERE+'/draw.py').read(); i=src.index('# upper deck\n'); j=src.index('a=np.frombuffer'); exec(src[:i]); KIND=sys.argv[3]
s2=open(HERE+'/draw2.py').read(); exec(s2[s2.index('def region'):s2.index("if KIND=='skyline'")])
WALL={'island':('#1a1a26','#4a4348','#ffb765','#f3e2c4'),'summit':('#141b2c','#5b5048','#c79a62','#f0dcbc'),'coliseum':('#1f1a2b','#8a7355','#d8b98a','#fff3d6'),'dome':('#0a1838','#2f4f86','#b9d3ff','#ffffff')}[KIND]
def field_side():
    q=src[src.index('# padded wall round the field'):j].replace("PK('#0a1838','#33517f')",f"PK('{WALL[0]}','{WALL[1]}')").replace("PK('#b9d3ff','#ffffff')",f"PK('{WALL[2]}','{WALL[3]}')"); exec(q,globals())
def poly(pts,col,a=1): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col,a); c.fill()
def lg(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(t,*(rgb(k) if isinstance(k,str) else k),a) for t,k,a in st]; return g
def rgl(x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.4,*col,a*.38); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
def pic(path,x,y,w,op=1):
    a=cv2.imread(path,-1).astype(np.float32); a[:,:,:3]*=a[:,:,3:]/255; h_,w_=a.shape[:2]; a=bytearray(a.clip(0,255).astype(np.uint8).tobytes()); pic.k=getattr(pic,'k',[])+[a]; s=C.ImageSurface.create_for_data(a,C.FORMAT_ARGB32,w_,h_,w_*4); c.save(); c.translate(x,y); c.scale(w/w_,w/w_); c.set_source_surface(s); c.get_source().set_filter(C.FILTER_GOOD); c.paint_with_alpha(op); c.restore()
V2=lambda h:rgb(h)
def flame(x,y,s):
    if DAY: return
    rgl(x,y-s*.6,s*7,(1,.55,.18),.55)
    for k,co in ((1,'#ff7a1a'),(.68,'#ffb53a'),(.36,'#fff0b0')): h=s*2.3*k; w=s*.62*k; c.move_to(x,y-h); c.curve_to(x+w*.3,y-h*.6,x+w*1.3,y-h*.45,x+w,y-h*.12); c.curve_to(x+w*.6,y+s*.12,x-w*.6,y+s*.12,x-w,y-h*.12); c.curve_to(x-w*1.25,y-h*.42,x-w*.1,y-h*.55,x,y-h); c.set_source_rgb(*rgb(co)); c.fill()
sides=((1,lambda x:x),(-1,lambda x:1088-x))
if KIND in('island','summit'):
    X0=(306 if KIND=='island' else 322)
if KIND=='island':
    lowT=lv(93,85); clubT=lv(87,76); ribT=lv(83,71); upT=lv(58,45); r=random.Random(4)
    # sea: deep at the horizon, clear and pale over the sand
    SEA=[(0,'#1c78b8','#13204f'),(.22,'#1a93c8','#1a2f66'),(.5,'#22b8cf','#214a80'),(.78,'#5fd9d3','#2f6f93'),(1,'#b8f1e2','#6d9aa8')]
    g=C.LinearGradient(0,69.6,0,91); [g.add_color_stop_rgb(t,*PK(n,d)) for t,d,n in SEA]; c.rectangle(0,69.6,W,26); c.set_source(g); c.fill()
    if not DAY: c.rectangle(0,58,W,12); c.set_source(lg(0,58,0,70,(0,(1,.55,.35),0),(1,(1,.62,.38),.75))); c.fill()
    pic(HERE+f'/terrain/island-{"day" if DAY else "night"}.png',0,0,W)
    rect(0,70.1,W,.7,(1,1,1) if DAY else (.75,.6,.8),.55 if DAY else .28)
    # reflections of the ridges, then swell and glitter
    for k in range(520):
        u=r.random()**1.4; y=71.2+u*17; w=(1.5+u*7)*r.uniform(.5,1.3); x=r.uniform(0,W); rf=max(0,1-u*2.6)*(abs(x-600)>80)
        rect(x,y,w,.22+u*.28,PK('#0b1a3a','#1b7f86') if r.random()<.45+rf*.4 else PK('#7f9fd8','#e8fffb'),r.uniform(.22,.55))
    mx=604
    for k in range(150):
        u=r.random(); y=70.8+u*18; w=r.uniform(1.4,4.6)*(1+u*1.3); x=mx+r.gauss(0,3.2+u*11); rect(x-w/2,y,w,.35+u*.35,PK('#ffe9c2','#ffffff'),r.uniform(.45,.95)*(1 if not DAY else .55))
    for y,a in((82,.5),(85.4,.75),(88.2,.95)):   # surf rolling in
        c.move_to(0,y); x=0
        while x<W: n=r.uniform(14,30); c.curve_to(x+n*.3,y-r.uniform(.4,1.5),x+n*.7,y-r.uniform(.2,1.3),x+n,y); x+=n
        c.set_line_width(.55+a*.6); c.set_source_rgba(*PK('#cfe0ff','#ffffff'),a*(1 if DAY else .6)); c.stroke()
    band(lambda x:89.4+.6*math.sin(x/23),lambda x:96,PK('#7b6a78','#f4dfae'),1,4)
    for k in range(260): rect(r.uniform(0,W),r.uniform(90.2,95),.8,.3,PK('#4e4560','#d5b67c'),.8)
    # an outrigger under sail and two far boats
    def boat(x,y,s,cl):
        c.save(); c.translate(x,y); c.scale(s,s); poly([(-7,0),(7,0),(9,-1.8),(5.4,-1),(-6,-1),(-9,-2)],rgb(PKH('#3a2230','#7a4524'))); line([(-3,.4),(-3,2),(4,2),(4,.4)],.4,rgb(PKH('#3a2230','#7a4524'))); line([(-5,2.2),(6,2.2)],.8,rgb(PKH('#54334a','#a8673a')))
        c.move_to(-1,-1.4); c.curve_to(3,-7,2.4,-12,-.5,-16); c.curve_to(6,-13.5,9.6,-7,7.6,-1.6); c.close_path(); c.set_source_rgb(*rgb(cl)); c.fill(); c.move_to(.6,-3.6); c.curve_to(3.4,-8,3,-11,1.2,-14); c.curve_to(4.6,-11.6,5.2,-7,3.6,-2.8); c.close_path(); c.set_source_rgba(1,1,1,.3); c.fill(); line([(-1,-1),(-.6,-16)],.45,rgb(PKH('#2a1a26','#5a3218'))); c.restore()
    PKH=lambda n,d:d if DAY else n
    boat(497,80.5,.92,PKH('#c9566a','#e8503a')); boat(676,74.6,.46,PKH('#d8c6d0','#ffffff')); boat(424,73.6,.36,PKH('#d8c6d0','#fff2c8'))
    # little thatched huts on the beach
    def hut(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); [line([(d,0),(d,-6)],.8,rgb(PKH('#2b1d25','#6d4526'))) for d in(-5,-1.7,1.7,5)]; rect(-5,-3.2,10,.8,rgb(PKH('#4a3036','#9a6a3c'))); rect(-4.6,-6,9.2,2.8,rgb(PKH('#ffc36b','#3e2a1c')),.9)
        poly([(-8,-5.4),(0,-12.4),(8,-5.4),(6.6,-4.4),(5,-5.2),(3.4,-4.3),(1.7,-5.2),(0,-4.3),(-1.7,-5.2),(-3.4,-4.3),(-5,-5.2),(-6.6,-4.4)],rgb(PKH('#5b4350','#c69a55')))
        for k in range(-6,7): line([(k*.18,-11.6),(k*1.15,-5)],.28,rgb(PKH('#3d2c3a','#8f6a34')),.8)
        c.restore()
    hut(444,92,1); hut(458,92.6,.8); hut(640,92,.95)
    # palms. each: foot x, foot y, height, lean, size of the crown, near or far
    def palm(x,y,h,ln,s,near,seed):
        q=random.Random(seed); tx,ty=x+ln,y-h; P=lambda t:((1-t)**2*x+2*(1-t)*t*(x+ln*.12)+t*t*tx,y-h*t); w0=.030*h**.5*6*s+.5
        L=[P(t/24) for t in range(25)]; wd=lambda t:w0*(1.25-.6*t+.9*max(0,.1-t)*6)
        a=[(p[0]-wd(k/24)/2,p[1]) for k,p in enumerate(L)]; b=[(p[0]+wd(k/24)/2,p[1]) for k,p in enumerate(L)]
        T1,T2,T3=[rgb(PKH(n,d)) for n,d in((('#4b3546','#a47c55'),('#2a2036','#6f4f35'),('#8c6470','#d3ad7d')) if near else (('#3c3150','#97836c'),('#2b2540','#77675a'),('#6a5574','#b9a78c')))]
        poly(a+b[::-1],T1); poly([((p[0]+n[0])/2+.1,p[1]) for p,n in zip(a,b)]+b[::-1],T2,.75); 
        for k in range(int(h/1.25)): t=k*1.25/h; p=P(t); ww=wd(t)/2; line([(p[0]-ww,p[1]),(p[0],p[1]+.45),(p[0]+ww,p[1])],.28,T2,.8); 
        line([(u[0]+.25,u[1]) for u in a],.3,T3,.9)
        F=[(['#0f3b2e','#14503a','#1b6a45'],['#2a8a4a','#46ab52','#86cf5a']),(['#0a1a30','#0e2538','#143346'],['#1b4553','#2a5f62','#4f8674'])][0 if DAY else 1]
        if not near: F=(['#2f7a5c','#3a8a62','#46996a'],['#5bab70','#73bd77','#97cf85']) if DAY else (['#1c2c50','#22365a','#294264'],['#30506e','#3b5f78','#567c86'])
        fr=[]
        for lay in (0,1):
            n=8 if lay==0 else 8
            for k in range(n): fr.append((lay,(-1.5+3*k/(n-1))+q.uniform(-.13,.13),q.uniform(.86,1.12)))
        fr.sort(key=lambda f:(f[0],-abs(f[1])))
        for lay,an,ln2 in fr:
            R=13.5*s*ln2*(1 if lay else .94); up=(.62 if lay else .95); ex=tx+math.sin(an)*R; ey=ty-math.cos(an)*R*up*.72+abs(math.sin(an))**1.5*R*(.62 if lay else .30); cx=tx+math.sin(an)*R*.55; cy=ty-math.cos(an)*R*.62-R*.34
            B=lambda t:((1-t)**2*tx+2*(1-t)*t*cx+t*t*ex,(1-t)**2*ty+2*(1-t)*t*cy+t*t*ey); cols=F[lay]; N=22
            for sd in(-1,1):
                for m in range(2,N+1):
                    t=m/N; p=B(t); p2=B(min(1,t+.02) if t<.99 else .97); dx,dy=p2[0]-p[0],p2[1]-p[1]; 
                    if t>=.99: dx,dy=-dx,-dy
                    l=math.hypot(dx,dy) or 1; dx/=l; dy/=l; ll=R*.40*math.sin(math.pi*(.16+.80*t))**.8; nx,ny=-dy*sd,dx*sd; ax,ay=dx*.62+nx*.62,dy*.62+ny*.62+.55; k=math.hypot(ax,ay); ax,ay=ax/k*ll,ay/k*ll
                    co=rgb(cols[0 if ny>0 and sd*1 else 1] if q.random()<.75 else cols[2]); c.move_to(*p); c.curve_to(p[0]+ax*.4+dx*.35,p[1]+ay*.35,p[0]+ax*.8,p[1]+ay*.75,p[0]+ax,p[1]+ay); c.curve_to(p[0]+ax*.6-dx*.3,p[1]+ay*.75,p[0]+ax*.25-dx*.5*s,p[1]+ay*.3,p[0]-dx*.55*s,p[1]-dy*.55*s); c.set_source_rgb(*co); c.fill()
            c.move_to(tx,ty); c.curve_to(tx+(cx-tx)*.67,ty+(cy-ty)*.67,ex+(cx-ex)*.67,ey+(cy-ey)*.67,ex,ey); c.set_line_width(.42*s+.1); c.set_source_rgb(*rgb(cols[2])); c.stroke()
        for d,e in((-1.1,.9),(.9,1.1),(0,1.7)): c.arc(tx+d*s,ty+e*s,1.05*s,0,7); c.set_source_rgb(*rgb(PKH('#3a2430','#8a5a2c'))); c.fill(); c.arc(tx+d*s-.3*s,ty+e*s-.3*s,.35*s,0,7); c.set_source_rgba(1,1,1,.35); c.fill()
    FAR=[(526,91,22,-3,.52),(536,92,17,3,.45),(560,91.5,19,-2,.46),(478,92,26,5,.6),(620,92,25,5,.58),(659,92,29,-4,.62),(712,92,27,4,.62),(388,92,30,4,.66),(330,92,34,3,.7),(752,92,33,-5,.7)]
    NEAR=[(424,95,57,-9,1.0),(408,95,44,-13,.92),(466,96,38,6,.86),(684,95,59,9,1.02),(700,95,45,14,.92),(633,96,35,-7,.84),(362,95,64,-6,1.05),(728,95,64,4,1.05),(343,95,49,-10,.95),(747,95,50,12,.95)]
    SIDE=[(268,60,48,-6,.98),(212,56,46,7,.95),(150,52,44,-7,.95),(92,48,40,6,.92),(36,44,36,-5,.9)]
    for k,p in enumerate(FAR): palm(*p,False,k)
    for k,p in enumerate([(a,b,d,e,f) for a,b,d,e,f in SIDE]+[(1088-a+4,b,d*1.03,-e,f) for a,b,d,e,f in SIDE]): palm(*p,True,40+k)
    for k,p in enumerate(NEAR): palm(*p,True,70+k)
    # low stands on the two sides, each under a long thatched roof on timber posts
    THT=lambda x:upT(x)-15; THB=lambda x:upT(x)-5.4
    for s,X in sides:
        region([(X(-20),-5),(X(X0),-5),(X(X0),upT(X0)-2),(X(X0+16),clubT(X0)),(X(X0+22),lowT(X0)+1),(X(-20),140)])
        band(THB,upT,PK('#140f1c','#4b3a2e'))
        for x in range(0,W,12): rect(x+3.5,upT(x)-4.6,5,2.6,PK('#ffbd66','#f0d6a0'),.85 if not DAY else .28)
        deck(ribT,upT,10,2.5,*((1.02,.76) if DAY else (1.0,.55)),3 if s>0 else 4); tunnels(ribT,upT,.22,.52,0,2.6); shade(upT,ribT,[(0,.5),(.35,.14),(1,0)])
        c.restore()
        region([(X(-20),-5),(X(X0+8),-5),(X(X0+8),THB(X0)+2),(X(-20),THB(0)+4)])
        band(THT,THB,PK('#4a3645','#bb8f4e')); q=random.Random(8+s)
        for x in np.arange(0,W,.9): t=THT(x); b=THB(x); y0=t+q.uniform(0,6); line([(x,y0),(x+q.uniform(-.5,.5),min(b,y0+q.uniform(3,6)))],.34,PK(q.choice(['#6d5160','#33253a','#8a6a6a']),q.choice(['#dfb670','#96703a','#f0cd8a','#835f2f'])),.8)
        for k in (.36,.68): 
            for x in np.arange(0,W,1.1): y=mix(THT,THB,k)(x); line([(x,y-.4),(x+q.uniform(-.3,.3),y+q.uniform(.7,2))],.4,PK('#261b2c','#7d5a2c'),.75)
        for x in np.arange(0,W,1): y=THB(x)-.3; line([(x,y),(x+q.uniform(-.4,.4),y+q.uniform(.8,2.2))],.55,PK(q.choice(['#5a4350','#3a2a3a']),q.choice(['#c99c57','#a67c40'])))
        curve(THT,1.5,PK('#7f6270','#e6c588')); curve(THT,.5,PK('#c79a8a','#fff0cc'),.9,-.6); c.restore()
        for x in range(26,int(X0),34): xx=X(x); line([(xx,THB(xx)+.5),(xx,ribT(xx)-1)],1.5,PK('#5a3c36','#8a5a30')); line([(xx-.4,THB(xx)+.5),(xx-.4,ribT(xx)-1)],.4,PK('#a87458','#d3a06a')); line([(xx-4,THB(xx)+.8),(xx,THB(xx)+5)],.7,PK('#5a3c36','#8a5a30')); line([(xx+4,THB(xx)+.8),(xx,THB(xx)+5)],.7,PK('#5a3c36','#8a5a30'))
        e=[(X(X0),upT(X0)-1),(X(X0+16),clubT(X0)),(X(X0+22),lowT(X0)+1),(X(X0+33),lowT(X0)+1),(X(X0+26),clubT(X0)),(X(X0+9),upT(X0)-1)]; poly(e,PK('#241a28','#8a6b4c')); line([e[0],e[1],e[2]],.8,PK('#c98f6a','#ffe2b0'),.85)
        for k in range(1,8): a=k/8; p=(e[0][0]+(e[1][0]-e[0][0])*a,e[0][1]+(e[1][1]-e[0][1])*a); line([p,(p[0]+9.4*s,p[1])],.35,PK('#5a4048','#c39b6c'))
        region([(X(-20),-5),(X(X0+14),-5),(X(X0+20),lowT(X0)+1),(X(-20),140)]); band(ribT,clubT,PK('#0d0a14','#221a18')); band(clubT,lowT,PK('#2a1d22','#8b5f38'))
        for x in np.arange(0,W,2.1): line([(x,clubT(x)),(x,lowT(x))],.35,PK('#110b12','#5d3c20')); rect(x+.4,clubT(x)+.3,.35,lowT(x)-clubT(x),PK('#7d5140','#cf9a62'),.5)
        for x in range(14,W,34): rect(x,mix(clubT,lowT,.3)(x),1.6,2.6,PK('#ffcf80','#ffe6b0')); (not DAY) and rgl(x+.8,mix(clubT,lowT,.4)(x),9,(1,.7,.35),.4)
        curve(ribT,.5,PK('#ffc98a','#ffffff'),.8,-.2); c.restore()
    deck(wall,lowT,11,2.75,*((1.08,.78) if DAY else (1.18,.64)),5); tunnels(wall,lowT,.42,.68,0,3.0)
    for x in(122,240,848,966): bank(x,THT(x)-13,6,2,pole=THT(x))
    # lava-stone rim round the bowl, bamboo rail and torches
    band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.5,PK('#1c1722','#554b4c')); q=random.Random(3); x=0
    while x<W:
        w=q.uniform(3.4,6.5); y=lowT(x)
        for dy,h in((-2.3,1.3),(-.9,1.1)): rect(x+.2+(q.uniform(-1,1) if dy>-1 else 0),y+dy,w-.45,h,PK(q.choice(['#2f2836','#3a3040','#262030']),q.choice(['#6c6060','#7b6d69','#5d5253'])))
        x+=w
    curve(lowT,.7,PK('#b98a5a','#e9c78e'),1,-3.2); [line([(x,lowT(x)-2.4),(x,lowT(x)-4.6)],.4,PK('#8a6446','#c79f64')) for x in range(X0+34,W-X0-30,6)]; region([(X0+30,0),(W-X0-30,0),(W-X0-30,140),(X0+30,140)]); curve(lowT,.55,PK('#c79a68','#f2d8a4'),1,-4.6); c.restore()
    for x in range(X0+38,W-X0-30,34): y=lowT(x)-3; line([(x,y),(x,y-8)],.9,PK('#6b4636','#8a5c32')); poly([(x-1.5,y-10.4),(x+1.5,y-10.4),(x+.8,y-7.6),(x-.8,y-7.6)],PK('#3a2a30','#5a3b22')); flame(x,y-10.2,1.7)
elif KIND=='summit':
    lowT=lv(89,78); clubT=lv(82,68); ribT=lv(78,63); upT=lv(49,34); r=random.Random(6)
    PKH=lambda n,d:d if DAY else n
    if not DAY: c.rectangle(0,0,W,90); c.set_source(lg(0,0,0,88,(0,(.35,.55,.95),0),(.35,(.42,.62,1),.22),(1,(.55,.72,1),.5))); c.fill()
    pic(HERE+f'/terrain/summit-{"day" if DAY else "night"}.png',0,3,W)
    def pine(x,y,h,near,seed):
        q=random.Random(seed); w=h*.30; D,M,LT=[rgb(k) for k in ((['#12382f','#1d5140','#357a55'] if near else ['#2a5a50','#386e5e','#4f8a70']) if DAY else (['#050f20','#0a1c30','#17384a'] if near else ['#0d2038','#142c46','#214460']))]
        rect(x-h*.02,y-h*.1,h*.04,h*.1,rgb(PKH('#1a1420','#5a3d28'))); n=7
        for k in range(n):
            a=k/n; yb=y-h*.07-h*.80*a; ww=w*(1-a)**.86+h*.02; yt=yb-h*.27*(1-a*.35); pts=[(x,yt)]; m=4
            for u in range(1,m+1): pts+= [(x+ww*u/m,yt+(yb-yt)*(u/m)**.85+h*.012),(x+ww*(u/m-.10),yb-(yb-yt)*(1-u/m)*.72-h*.012)]
            right=pts[1:]; left=[(2*x-p[0]+q.uniform(-.1,.1),p[1]) for p in right][::-1]; poly([(x,yt)]+right+[(x,yb-h*.02)]+left,M if k%2 else tuple(v*.92 for v in M)); poly([(x,yt)]+right+[(x+w*.05,yb-h*.02)],D,.75); line([(x,yt)]+left[::-1][:5],.10+h*.006,LT,.95)
    for x in np.arange(-5,W+5,3.1): pine(x+r.uniform(-1.4,1.4),84+r.uniform(-3.5,.5),r.uniform(6,11),False,int(x*7))
    PINES=[]
    # a ski lodge with lit windows, and a cable car climbing past it
    def lodge(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); W1,W2,RF=rgb(PKH('#3a2630','#8a5733')),rgb(PKH('#24181f','#5f3a20')),rgb(PKH('#51618c','#eef4fb')); GL=rgb(PKH('#ffcf7a','#7fa6c6'))
        for ox,w,hh in((-13,12,8),(9,14,7),(-2,15,11)):
            rect(ox-w/2,-hh,w,hh,W1); [rect(ox-w/2,-hh+k*1.3,w,.25,W2,.8) for k in range(int(hh/1.3)+1)]; poly([(ox-w/2,-hh),(ox,-hh-w*.42),(ox+w/2,-hh)],W1); poly([(ox-w/2-1.8,-hh+1),(ox,-hh-w*.42-1.5),(ox+w/2+1.8,-hh+1),(ox+w/2+.9,-hh+1.8),(ox,-hh-w*.42+.6),(ox-w/2-.9,-hh+1.8)],RF)
            for k in range(3): [rect(ox-w*.36+k*w*.27,-hh+2+v*3.4,w*.17,1.9,GL,.98) for v in range(int((hh-1)/3.6))]
            rect(ox-.9,-hh-w*.42+2.6,1.8,1.9,GL)
        rect(-20,-1.6,38,1.6,rgb(PKH('#2c3044','#8d8f98'))); rect(3.4,-21,1.8,6,rgb(PKH('#3a3f58','#7b7d88'))); (not DAY) and rgl(-2,-5,26,(1,.72,.35),.5); c.restore()
    CB=lambda x,o=0:18+o+(x-330)*.105+18*(1-((x-560)/250)**2)*.55
    for o in(0,2.2): c.move_to(326,CB(326,o)); [c.line_to(x,CB(x,o)) for x in range(330,768,6)]; c.set_line_width(.32); c.set_source_rgba(*PK('#8fb0e6','#3c4a60'),.9); c.stroke()
    for x,co in((432,'#e23b46'),(655,'#f2b632')): y=CB(x); line([(x,y),(x,y+4)],.5,PK('#8fb0e6','#3c4a60')); c.move_to(x-3.6,y+4); c.curve_to(x-3.6,y+3,x+3.6,y+3,x+3.6,y+4); c.line_to(x+3,y+9.4); c.line_to(x-3,y+9.4); c.close_path(); c.set_source_rgb(*[v*(1 if DAY else .72) for v in rgb(co)]); c.fill(); [rect(x-2.8+k*1.95,y+4.9,1.6,2.3,PK('#ffdf9c','#d6ecfb')) for k in range(3)]
    lodge(604,88,1.0)
    for k,(x,h) in enumerate([(a+r.uniform(-1.5,1.5),(r.uniform(13,22) if 400<a<690 else r.uniform(18,29)+max(0,(abs(a-544)-150)*.07))) for a in np.arange(300,790,5.2) if not 578<a<628]+[(576,24),(633,26)]): PINES.append([round(float(x),1),round(float(h),1)]); pine(x,91+r.uniform(-.6,1),h,True,300+k)
    # two stands under steep chalet roofs, with timber frames and stone piers
    tri=lambda x:1-abs(((x-544+34)%68)-34)/34; RT=lambda x:upT(x)-9-17*tri(x)**1.0; RB=lambda x:upT(x)-4.6-15*tri(x)
    for s,X in sides:
        region([(X(-20),-5),(X(X0),-5),(X(X0),upT(X0)-2),(X(X0+15),clubT(X0)),(X(X0+22),lowT(X0)+1),(X(-20),140)])
        band(RB,upT,PK('#120d18','#4a3426'),1,2)
        for x in range(0,W,3): line([(x,RB(x)),(x,upT(x))],.35,PK('#2b1d22','#6a492f'),.8)
        for q in range(-8,8): xm=544+q*68+34-34; 
        deck(ribT,upT,13,2.45,*((1.02,.74) if DAY else (1.0,.52)),3 if s>0 else 4); tunnels(ribT,upT,.18,.42,0,2.6); shade(upT,ribT,[(0,.55),(.35,.16),(1,0)]); c.restore()
        region([(X(-20),-9),(X(X0+7),-9),(X(X0+7),140),(X(-20),140)])
        TM,TL,TD=PK('#5a3a30','#94602f'),PK('#a9714e','#d59a58'),PK('#2a1a1c','#5f3a1c')
        for q in range(-8,9):   # trusses inside each gable
            xm=544+q*68; 
            for sx in(-1,1):
                a,b=(xm,RB(xm)),(xm+sx*34,RB(xm+sx*34)); 
            yb=upT(xm)-3.4; line([(xm-30,yb),(xm+30,yb)],1.7,TM); line([(xm-30,yb-.6),(xm+30,yb-.6)],.4,TL); line([(xm,yb),(xm,RB(xm)+1)],1.5,TM); line([(xm-.45,yb),(xm-.45,RB(xm)+1)],.4,TL)
            for sx in(-1,1): line([(xm,yb),(xm+sx*16,RB(xm+sx*16)+1)],1.2,TM); line([(xm+sx*16,yb),(xm+sx*16,RB(xm+sx*16)+1)],1,TM)
            c.arc(xm,yb+2.2,1.1,0,7); c.set_source_rgb(*PK('#ffdf9c','#fff2cf')); c.fill(); (not DAY) and rgl(xm,yb+2,15,(1,.72,.36),.5)
        band(RT,RB,PK('#34406a','#6d7488'),1,1); 
        for k in range(1,5): c.move_to(-9,mix(RT,RB,k/5)(-9)); [c.line_to(x,mix(RT,RB,k/5)(x)) for x in range(-8,W+9,1)]; c.set_line_width(.35); c.set_source_rgba(*PK('#1c2646','#474d60'),.9); c.stroke()
        for x in np.arange(0,W,2.3): line([(x,RT(x)),(x,RB(x))],.25,PK('#1c2646','#474d60'),.6)
        for f,w,co in((lambda x:RB(x),1.7,TM),(lambda x:RB(x)-.6,.45,TL),(lambda x:RT(x)-.2,2.1,PK('#a9c0ea','#ffffff')),(lambda x:RT(x)+.9,.5,PK('#6f8cc4','#b9cde2'))): c.move_to(-9,f(-9)); [c.line_to(x,f(x)) for x in range(-8,W+9,1)]; c.set_line_width(w); c.set_source_rgb(*co); c.stroke()
        for q in range(-8,9): x=544+34+q*68; c.rectangle(x-1.7,RB(x)-.5,3.4,ribT(x)-RB(x)); c.set_source_rgb(*TM); c.fill(); rect(x-1.7,RB(x)-.5,.9,ribT(x)-RB(x),TL); rect(x+1,RB(x)-.5,.7,ribT(x)-RB(x),TD); [line([(x,RB(x)+10),(x+sx*8,RB(x+sx*8)+1)],1.1,TM) for sx in(-1,1)]
        c.restore()
        e=[(X(X0),upT(X0)-1),(X(X0+15),clubT(X0)),(X(X0+22),lowT(X0)+1),(X(X0+34),lowT(X0)+1),(X(X0+26),clubT(X0)),(X(X0+10),upT(X0)-1)]; poly(e,PK('#20243a','#8f8a86')); region(e); q=random.Random(5)
        for k in range(60): x=min(p[0] for p in e)+q.uniform(-2,38); y=upT(X0)+q.uniform(-2,46); rect(x,y,q.uniform(2.5,5),q.uniform(1.3,2.2),PK(q.choice(['#2c3250','#363c5c','#181c30']),q.choice(['#a7a19b','#7b7672','#b9b3aa'])),.9)
        c.restore(); line([e[0],e[1],e[2]],.8,PK('#8fb0e6','#ffffff'),.85)
        region([(X(-20),-5),(X(X0+13),-5),(X(X0+20),lowT(X0)+1),(X(-20),140)]); glass(clubT,lowT,9.4,11 if s>0 else 12,.7); band(ribT,clubT,PK('#0a0d1c','#241d1a')); curve(ribT,.6,PK('#d59a62','#ffe2b4'),.9,-.2); [rect(x-1.3,clubT(x),2.6,lowT(x)-clubT(x),TM) for x in range(0,W,34)]; c.restore()
    deck(wall,lowT,12,2.75,*((1.08,.76) if DAY else (1.18,.62)),5); tunnels(wall,lowT,.42,.68,0,3.0)
    q=random.Random(3); band(lambda x:lowT(x)-2.2,lambda x:lowT(x)+.6,PK('#1a2036','#6f6a68')); x=0
    while x<W: w=q.uniform(3,6); y=lowT(x); rect(x+.2,y-1.9,w-.4,1.1,PK(q.choice(['#2c3250','#363c5c','#232842']),q.choice(['#a7a19b','#8b8580','#b9b3aa']))); rect(x+q.uniform(-1,1),y-.6,w-.4,1,PK(q.choice(['#2c3250','#363c5c','#232842']),q.choice(['#a7a19b','#8b8580','#b9b3aa']))); x+=w
    region([(X0+30,0),(W-X0-30,0),(W-X0-30,140),(X0+30,140)]); [line([(x,lowT(x)-2),(x,lowT(x)-5)],.7,PK('#5a3a30','#94602f')) for x in range(X0,W-X0,8)]; curve(lowT,.8,PK('#a9714e','#d59a58'),1,-5); curve(lowT,.5,PK('#5a3a30','#94602f'),1,-3.4); c.restore()
    for x in (92,228,1088-228,996): bank(x,upT(x)-31 if 0 else (4 if x in(92,996) else 6),6,2,pole=RT(x)+1)
    for x in(X0+22,W-X0-22): bank(x,13,6,3,pole=lowT(x)-2)
elif KIND=='coliseum':
    A0,A1,A2,A3=lv(78,67),lv(52.5,40.5),lv(29.5,17.5),lv(14.5,3.5); r=random.Random(9)
    ST=['#e9d2a4','#dcc08c','#cda972','#f3e2bb','#d6b680','#c39c66'] if DAY else ['#4a3f55','#40364d','#372e46','#55495e','#443a50','#30283f']
    LT,MD,DK,SH=[rgb(k) for k in (('#fff1cf','#d9bc88','#a27e4e','#5c4229') if DAY else ('#8c7a86','#463b52','#241d33','#120e1e'))]
    def stone(top,bot,n,seed):
        q=random.Random(seed); band(top,bot,MD,1,4)
        for k in range(n):
            f,g_=mix(top,bot,k/n),mix(top,bot,(k+1)/n); x=-q.uniform(0,6)
            while x<W:
                w=q.uniform(4,8.5); h=g_(x)-f(x); y=f(x+w/2); rect(x+.14,y+.12,w-.28,h-.24,rgb(q.choice(ST)),q.uniform(.55,1)); rect(x+.14,y+.12,w-.28,.22,LT,.35); 
                if q.random()<.10: c.arc(x+q.uniform(1,w-1),y+h*q.uniform(.3,.7),q.uniform(.25,.5),0,7); c.set_source_rgba(*SH,.65); c.fill()
                x+=w
    def bays():  # four arches, then a narrow bay where a team banner hangs
        for q in range(-5,6):
            for k in range(4): yield 544+q*136+(k-1.5)*28,'arch',q*4+k
            yield 544+q*136+68,'ban',q
    def cols():
        for q in range(-5,6):
            for k in range(-2,3): yield 544+q*136+k*28
    def arch(x,w,y0,y1): c.move_to(x-w,y1); c.line_to(x-w,y0+w); c.arc(x,y0+w,w,math.pi,0); c.line_to(x+w,y1); c.close_path()
    def person(x,y,h,kind,q):  # a statue on its plinth
        c.save(); c.translate(x,y); c.scale(h/12,h/12); a,b,d=(rgb('#fff6e2'),rgb('#cdb48c'),rgb('#8d7350')) if DAY else (rgb('#e6b27a'),rgb('#93684f'),rgb('#3f2c38')); rect(-2.6,-1.7,5.2,1.7,b); rect(-2.6,-1.7,5.2,.5,a); rect(-2,-2.1,4,.5,d)
        poly([(-1.7,-2),(-1.9,-5.4),(-1.5,-8.7),(1.5,-8.7),(1.8,-5.2),(1.9,-2)],b); poly([(-1.7,-2),(-1.9,-5.4),(-1.5,-8.7),(.1,-8.7),(-.4,-5),(-.2,-2)],a); line([(-.9,-8),(1,-5),(.8,-2.1)],.35,d); line([(.7,-8.4),(1.4,-5)],.3,d); c.arc(0,-10,1.15,0,7); c.set_source_rgb(*b); c.fill(); c.arc(-.3,-10.1,.8,0,7); c.set_source_rgb(*a); c.fill()
        if kind==0: line([(1.4,-8.2),(3,-10),(3.1,-12)],.95,b); line([(3.1,-13.4),(3.1,-1.8)],.4,d)
        elif kind==1: line([(-1.4,-8.2),(-2.9,-6.6),(-2.2,-5)],.9,a); c.arc(2.2,-6,1.7,0,7); c.set_source_rgb(*d); c.fill(); c.arc(2,-6.1,1.1,0,7); c.set_source_rgb(*b); c.fill()
        elif kind==2: line([(-1.3,-8.2),(-3,-10.4),(-2.6,-12.4)],.9,a); line([(1.4,-8.2),(2.7,-6.4),(1.6,-5.2)],.9,b)
        else: line([(-1.4,-8.2),(-2.6,-6),(-.6,-5.6)],.9,a); line([(1.4,-8.2),(2.5,-6),(.5,-5.4)],.9,b)
        c.restore()
    def tier(top,bot,n,w,rise,seed,statues):
        stone(top,bot,n,seed); q=random.Random(seed+50)
        for x,k,m in bays():
            t,b=top(x),bot(x); H_=b-t
            if k=='arch':
                y0=t+H_*rise; y1=b-1.2; c.save(); arch(x,w+1.9,y0-1.9,y1); c.set_source_rgb(*rgb('#f0dbaf' if DAY else '#6d5d6c')); c.fill()
                for v in range(13): a=math.pi+v*math.pi/12; line([(x+math.cos(a)*w,y0+w+math.sin(a)*w),(x+math.cos(a)*(w+1.9),y0+w+math.sin(a)*(w+1.9))],.22,DK,.85)
                for v in np.arange(y0+w+1.6,y1,2.1): line([(x-w-1.9,v),(x-w,v)],.2,DK,.7); line([(x+w,v),(x+w+1.9,v)],.2,DK,.7)
                arch(x,w,y0,y1); c.clip(); c.rectangle(x-w,y0,2*w,H_); c.set_source(lg(x-w,0,x+w,0,(0,'#d9bb85' if DAY else '#a9683c',1),(1,'#8f7048' if DAY else '#5a3530',1))); c.fill()
                off=1.9; arch(x+off,w-.2,y0+1.5,y1+2)
                if DAY: c.set_source(lg(0,y0,0,y1,(0,'#1f1712',1),(.55,'#3a2a1c',1),(1,'#6b4f33',1)))
                else: c.set_source(lg(0,y0,0,y1,(0,'#3a1510',1),(.45,'#9a3f14',1),(.8,'#f08a2a',1),(1,'#ffc65a',1)))
                c.fill()
                if DAY: c.rectangle(x-w,y0,2*w,H_*.5); c.set_source(lg(0,y0,0,y0+H_*.42,(0,(.05,.03,.02),.6),(1,(0,0,0),0))); c.fill()
                else: rgl(x+1,y1-1,w*1.7,(1,.78,.35),.75)
                if statues: person(x+.5,y1,min(H_*.60,13),(m*3+m//4)%4,q)
                else:
                    if m%2==0 and not DAY: poly([(x-2,y1-5),(x+2,y1-5),(x+1,y1-3),(x+.7,y1),(x-.7,y1),(x-1,y1-3)],rgb('#1c1016')); flame(x,y1-4.8,2.2)
                    for _ in range(q.randint(2,4)): px=x+q.uniform(-w+1.4,w-1); hh=q.uniform(4.6,5.6); c.arc(px,y1-hh+.5,.66,0,7); c.rectangle(px-.85,y1-hh+1,1.7,hh); c.set_source_rgba(.07,.05,.07,.92); c.fill()
                    line([(x-w,y1-2.6),(x+w,y1-2.6)],.35,DK); [line([(x+v,y1-2.6),(x+v,y1)],.22,DK) for v in np.arange(-w+1,w,1.4)]
                c.restore(); poly([(x-1.3,y0-2.6),(x+1.3,y0-2.6),(x+.8,y0+.7),(x-.8,y0+.7)],rgb('#fff0cc' if DAY else '#93808c')); line([(x-1.3,y0-2.6),(x-.8,y0+.7)],.25,DK)
            else:
                rect(x-7.6,t+H_*.14,15.2,H_*.8,DK,.45); rect(x-7,t+H_*.17,14,H_*.75,rgb('#e4cb98' if DAY else '#3f3549')); rect(x-7,t+H_*.17,14,.8,SH,.5); rect(x-7,t+H_*.17,.7,H_*.75,SH,.4)
                if statues: arch(x,4.9,t+H_*.22,b-2.2); c.set_source(lg(x-5,0,x+5,0,(0,'#3a2a1c' if DAY else '#301722',1),(1,'#9b7a50' if DAY else '#a4572c',1))); c.fill(); person(x,b-2.2,min(H_*.60,13),(m*3+1)%4,q)
        for x in cols():   # engaged columns: base, fluted shaft lit from the left, carved capital
            t,b=top(x),bot(x); h=b-t; cw=1.85; c.rectangle(x+cw,t+3,1.6,h-3); c.set_source_rgba(*SH,.38); c.fill()
            c.rectangle(x-cw,t+3,2*cw,h-4); c.set_source(lg(x-cw,0,x+cw,0,(0,MD,1),(.28,LT,1),(.6,MD,1),(1,DK,1))); c.fill(); [line([(x+v,t+4.6),(x+v,b-3)],.18,DK,.6) for v in(-1.1,-.35,.4,1.1)]
            rect(x-2.9,b-1.6,5.8,1.6,MD); rect(x-2.9,b-1.6,5.8,.4,LT); rect(x-2.4,b-2.7,4.8,1.1,rgb(ST[3])); rect(x-2.4,b-1.95,4.8,.25,DK)
            poly([(x-1.9,t+4.4),(x+1.9,t+4.4),(x+3,t+2.4),(x-3,t+2.4)],rgb(ST[3])); [c.arc(x+d,t+3.1,.75,0,7) or c.set_source_rgb(*LT) or c.fill() for d in(-2.1,2.1)]; [c.arc(x+d,t+3.1,.32,0,7) or c.set_source_rgb(*DK) or c.fill() for d in(-2.1,2.1)]; rect(x-3.2,t+1.7,6.4,.8,LT)
    def entab(f,s=1):  # carved band between the storeys
        band(lambda x:f(x)-3.4*s,lambda x:f(x)+2.0*s,rgb(ST[0]),1,4); curve(f,.35,DK,.8,-1.2*s)
        for x in np.arange(-2,W,3.4): rect(x,f(x)-1*s,1.5,1.5*s,rgb(ST[2])); rect(x,f(x)-1*s,.35,1.5*s,LT); rect(x+1.5,f(x)-1*s,.45,1.5*s,SH,.55)
        curve(f,.9*s,SH,.45,2.3*s); curve(f,1.2*s,LT,1,-3.4*s); curve(f,.4,DK,.8,-2.6*s)
    # attic: small square windows between flat pilasters, with corbels under the cornice
    stone(A3,A2,5,1); q=random.Random(77)
    for x,k,m in bays():
        t,b=A3(x),A2(x); 
        if k=='arch' and m%2==0: rect(x-3.2,t+5,6.4,5.6,rgb('#f0dbaf' if DAY else '#6d5d6c')); rect(x-2.3,t+5.8,4.6,4.4,PK('#e2802e','#3a2a1c')); rect(x-2.3,t+5.8,4.6,1.3,SH,.6); rect(x-2.3,t+5.8,1,4.4,SH,.45)
        elif k=='arch': c.arc(x,t+7.9,2.9,0,7); c.set_source_rgb(*rgb('#f0dbaf' if DAY else '#6d5d6c')); c.fill(); c.arc(x,t+7.9,2.1,0,7); c.set_source_rgb(*rgb(ST[2])); c.fill(); c.arc(x+.3,t+8.2,1.4,0,7); c.set_source_rgb(*rgb(ST[4])); c.fill()
    for x in cols(): t,b=A3(x),A2(x); rect(x-1.5,t+2.6,3,b-t-4,LT,.55); rect(x+1,t+2.6,.5,b-t-4,SH,.5); rect(x-2.2,t+2.6,4.4,1,LT)
    for x in np.arange(3,W,5.6): t=A3(x); rect(x,t+1.6,1.9,1.9,rgb(ST[0])); rect(x+1.9,t+1.6,.6,1.9,SH,.5)
    curve(A3,2,rgb(ST[3]),1,.6); curve(A3,.7,LT,1,-.4); curve(A3,.5,SH,.5,1.8)
    tier(A2,A1,8,8.4,.25,2,True); entab(A2); tier(A1,A0,9,9.2,.24,3,False); entab(A1)
    # weather: rain streaks under the ledges, stains, cracks and a little green in the joints
    for f,l_ in((A3,9),(A2,12),(A1,14)):
        for _ in range(150): x=q.uniform(0,W); y=f(x)+q.uniform(1,3); w=q.uniform(.5,1.9); h=q.uniform(3,l_); c.rectangle(x,y,w,h); c.set_source(lg(0,y,0,y+h,(0,SH,q.uniform(.12,.34)),(1,SH,0))); c.fill()
    for _ in range(26):
        x=q.uniform(0,W); y=q.choice([A3,A2,A1])(x)+q.uniform(3,10); p=[(x,y)]; [p.append((p[-1][0]+q.uniform(-1.6,1.6),p[-1][1]+q.uniform(.8,1.8))) for _ in range(5)]; line(p,.28,SH,.75)
    def ivy(x,y,n,s):
        for _ in range(n): c.arc(x+q.gauss(0,s),y+abs(q.gauss(0,s*.8)),q.uniform(.5,1.1),0,7); c.set_source_rgb(*rgb(q.choice(['#4f7a3a','#6a9445','#3c622f'] if DAY else ['#16261f','#1f3327','#101c18']))); c.fill()
    for x in(70,180,298,398,462,866,960,1040): ivy(x,A2(x)-3+q.choice([0,23]),26,2.6)
    # the broken stretch of the upper wall
    t3,t2,t1=A3(700)-9,A2(700),A1(700)-4.2; br=[(585,-9),(587,A3(587)-1),(591,A3(590)+3.6),(599,A3(600)+4.6),(600,A3(600)+9.6),(609,A3(609)+10.4),(611,t2-4),(622,t2-3.4),(624,t2+2.4),(633,t2+3.2),(635,t2+8.6),(644,t2+9.6),(646,t2+14.8),(655,t2+15.6),(657,t1-1.6),(670,t1-.4),(676,t1),(744,t1),(752,t1-2.4),(757,t1-3),(759,t2+13),(768,t2+12.2),(770,t2+6.4),(781,t2+5.4),(783,t2-3),(796,t2-3.8),(798,A3(798)+9),(808,A3(808)+8),(810,A3(810)+3),(820,A3(820)+2.4),(824,A3(824)-1),(826,-9)]
    c.save(); c.move_to(*br[1]); [c.line_to(*p) for p in br[2:-1]]; c.set_line_join(C.LINE_JOIN_MITER); c.set_line_width(6.4); c.set_source_rgb(*DK); c.stroke(); c.move_to(*br[1]); [c.line_to(*p) for p in br[2:-1]]; c.set_line_width(5.2); c.set_source_rgb(*rgb('#b8935c' if DAY else '#2f2639')); c.stroke()
    for a,b in zip(br[2:-3],br[3:-2]):
        for t in np.linspace(.1,.9,3): x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; w=q.uniform(1.5,3); rect(x-w/2+q.uniform(-1.4,1.4),y+q.uniform(-1.2,1.4),w,q.uniform(1,1.6),rgb(q.choice(ST)),.9)
    c.move_to(*br[0]); [c.line_to(*p) for p in br[1:]]; c.close_path(); c.set_operator(C.OPERATOR_CLEAR); c.fill(); c.set_operator(C.OPERATOR_OVER); c.restore()
    for a,b in zip(br[1:-1],br[2:-1]):
        if abs(b[0]-a[0])>abs(b[1]-a[1]): line([a,b],.8,LT,.95)
        else: line([a,b],.4,LT if b[1]>a[1] else SH,.6)
    for x,w,h in((682,4.6,3),(688,3,2),(712,5.6,3.4),(719,3.6,2.4),(735,4,2.6),(604,2.6,2)):  # fallen blocks
        y=(t1 if x>650 else A3(600)+9.6); poly([(x,y),(x+.5,y-h),(x+w,y-h+.4),(x+w+.5,y)],rgb(ST[1])); line([(x+.5,y-h),(x+w,y-h+.4)],.45,LT); poly([(x+w-.9,y-h+.4),(x+w,y-h+.4),(x+w+.5,y),(x+w-.4,y)],DK,.7)
    for x,y in((628,t2+3),(662,t1-1),(727,t1),(764,t2+12.6),(790,t2-3.4)): ivy(x,y-.6,16,1.7)
    # a column left standing on its own in the gap
    x=700; y=t1; rect(x-3,y-1.6,6,1.6,rgb(ST[3])); c.rectangle(x-1.9,y-15,3.8,13.4); c.set_source(lg(x-1.9,0,x+1.9,0,(0,MD,1),(.3,LT,1),(1,DK,1))); c.fill(); [line([(x+v,y-14.4),(x+v,y-2)],.18,DK,.7) for v in(-1.1,-.3,.5,1.2)]; poly([(x-1.9,y-15),(x-1.7,y-16.6),(x-.4,y-15.8),(x+.6,y-17.4),(x+1.9,y-15.4)],rgb(ST[3])); [line([(x-1.9,y-v),(x+1.9,y-v)],.25,DK,.7) for v in(5.4,10)]
    # seats run right up to the arcade
    band(lambda x:A0(x)-1.8,lambda x:A0(x)+1.2,rgb(ST[3])); deck(wall,A0,16,2.7,*((1.10,.78) if DAY else (1.15,.58)),5); tunnels(wall,A0,.56,.76,0,3.0); shade(A0,wall,[(0,.42),(.14,.14),(.4,.01),(1,0)]); curve(A0,2,rgb(ST[3]),1,-.7); curve(A0,.6,LT,1,-1.7); curve(A0,.5,SH,.6,.6)
    if not DAY:
        for x,k,m in bays():
            if k=='ban' and not 600<x<840: y=A3(x); poly([(x-3.4,y-4.6),(x+3.4,y-4.6),(x+1.8,y-1.8),(x+1.4,y),(x-1.4,y),(x-1.8,y-1.8)],rgb('#2a1c26')); flame(x,y-4.4,2.6)
    else:
        for x,k,m in bays():
            if k=='ban' and not 600<x<840: y=A3(x); poly([(x-3.4,y-4.6),(x+3.4,y-4.6),(x+1.8,y-1.8),(x+1.4,y),(x-1.4,y),(x-1.8,y-1.8)],rgb('#7a5c3a')); line([(x-3.4,y-4.6),(x+3.4,y-4.6)],.6,LT)
    for x in(68+34,238+34,408+34,646+34,816+34,986+34):
        y=lv(7,4)(x)-1; bank(x,y,6,2,pole=(t1 if x==680 else A3(x)-.6))
else:
    lowT=lv(90,80); clubT=lv(83,71.5); ribT=lv(79,66.5); upT=lv(56,47); r=random.Random(12)
    RG=lambda x:27+18.5*(abs(x-544)/544)**2.0  # far edge of the roof: a long shallow arch
    # city beyond the glass, faint
    for layer in(0,1):
        x=0
        while x<W: w=r.uniform(8,20); h=r.uniform(9,24 if layer else 27); col=PK('#1b2f63' if layer else '#24407c','#86a5c4' if layer else '#a9c3da'); rect(x,64-h-6,w,h+8,col,.85); [rect(x+1.5+a*2.4,64-h-4+b*3,1.1,1.4,PK('#ffdf9a','#dcecf8'),(.7 if r.random()<.45 else .08) if not DAY else .35) for a in range(int((w-2)/2.4)) for b in range(6)]; x+=w+r.uniform(-1,3)
    band(RG,upT,(.55,.76,.95) if DAY else (.10,.20,.46),.30 if DAY else .38,4)
    # the glass wall between seats and roof: tall panes on slim fins, with reflections
    for x in np.arange(-544%17,W,17): x0=x; line([(x0,RG(x0)),(x0,upT(x0))],.75,PK('#8fbcff','#f4f8fc'),.9); line([(x0+.6,RG(x0)),(x0+.6,upT(x0))],.35,PK('#20407c','#7d93ad'),.9)
    for t in(.36,.70): curve(mix(RG,upT,t),.35,PK('#8fbcff','#f4f8fc'),.7)
    for x in range(-20,W,51): f0=RG(x)+1; f1=upT(x); poly([(x+9,f0),(x+15,f0),(x+3,f1),(x-3,f1)],(1,1,1),.16 if DAY else .07)
    # see-through roof: panels between ribs that sweep up and over the field
    RIB=lambda k,t:(544+k*(1+1.25*t**1.3),0); 
    def RF(x,t):  # t 0 at the far edge, 1 just past the top of the picture
        return RG(x)*(1-t)-(9+8*(abs(x-544)/544)**2)*t
    TT=[0,.12,.27,.45,.66,.92,1]; xs=lambda k,t:544+k*(1+.62*t)
    for a,b in zip(TT,TT[1:]):
        for k in range(-578,578,34):
            p=[(xs(k,a),RF(xs(k,a),a)),(xs(k+34,a),RF(xs(k+34,a),a)),(xs(k+34,b),RF(xs(k+34,b),b)),(xs(k,b),RF(xs(k,b),b))]; v=.5+.5*math.sin(k*.021+a*5); 
            if DAY: poly(p,(.93,.975,1),.17+.20*v+.06*r.random())
            else: poly(p,(.42+.22*v,.62+.14*v,1),.26+.20*v*(1-a*.5)+.05*r.random())
            m=lambda u,w_:(p[0][0]+(p[1][0]-p[0][0])*u+(p[3][0]-p[0][0])*w_,p[0][1]+(p[1][1]-p[0][1])*u+(p[3][1]-p[0][1])*w_); poly([m(.12,.1),m(.34,.1),m(.16,.92),m(.06,.92)],(1,1,1),.30 if DAY else .16)
    for k in range(-578,579,34):
        P_=[(xs(k,t),RF(xs(k,t),t)) for t in np.linspace(0,1,14)]; line([(x+.7,y+.5) for x,y in P_],1.5,PK('#1c3a7a','#7f97b3'),.8); line(P_,1.1,PK('#cfe2ff','#ffffff')); 
    for t in TT[:-1]:
        c.move_to(-9,RF(-9,t)); [c.line_to(x,RF(x,t)) for x in range(-6,W+9,4)]; c.set_line_width((1.0 if t else 3.6)+t*.9); c.set_source_rgb(*PK('#a9caff' if t else '#dcebff','#f7fbff')); c.stroke()
        c.move_to(-9,RF(-9,t)+(.9 if t else 2.4)); [c.line_to(x,RF(x,t)+(.9 if t else 2.4)) for x in range(-6,W+9,4)]; c.set_line_width(.5 if t else 1.1); c.set_source_rgb(*PK('#2c56a4','#93a9c2')); c.stroke()
    curve(RG,.8,PK('#7fd0ff','#ffffff'),.95,4.2)
    if not DAY: 
        for w,a in((5,.10),(9,.05)): curve(RG,w,rgb('#7fc4ff'),a,3)
    # light rails tucked under the roof edge
    for x in range(34,W,68):
        if 330<x<760: continue
        y=RG(x)+7; rect(x-12,y-1.7,24,3.4,PK('#13264d','#4c5d76')); [c.arc(x-10+k*2.86,y,1.05,0,7) or c.set_source_rgb(*((.85,.9,.95) if DAY else (.97,.99,1))) or c.fill() for k in range(8)]; line([(x-8,y-1.6),(x-8,RG(x)+1)],.4,PK('#a9caff','#7f97b3')); line([(x+8,y-1.6),(x+8,RG(x)+1)],.4,PK('#a9caff','#7f97b3'))
    deck(ribT,upT,9,2.35,*((1.0,.76) if DAY else (1.0,.60)),3); tunnels(ribT,upT,.2,.52,0,2.6); shade(upT,ribT,[(0,.36),(.3,.1),(1,0)]); curve(upT,1.6,PK('#dcebff','#ffffff'),1,-.6); curve(upT,.5,PK('#3f73c8','#9fb3ca'),1,.5)
    band(ribT,clubT,PK('#050b1c','#1b2536')); curve(ribT,.6,PK('#bfe0ff','#ffffff'),.95,-.3)
    for x in range(0,W,5): line([(x,ribT(x)),(x,ribT(x)-2)],.2,(.75,.88,1),.6)
    glass(clubT,lowT,8.5,21,.8); curve(clubT,.9,PK('#dcebff','#ffffff'),1,.2)
    deck(wall,lowT,11,2.75,*((1.06,.78) if DAY else (1.18,.68)),5); tunnels(wall,lowT,.42,.68,0,3.0); shade(lowT,wall,[(0,.5),(.24,.2),(.6,.02),(1,0)]); curve(lowT,2.1,PK('#dcebff','#ffffff'),1,-.6); curve(lowT,.6,PK('#4fb0ff','#7fb6e6'),1,.7)
field_side()
if KIND=='island':  # planting along the field wall
    q=random.Random(31)
    def leafy(x,y,s):
        for k in range(9): a=-math.pi*(.08+.84*k/8); l=s*q.uniform(3.2,5.2); ex,ey=x+math.cos(a)*l,y+math.sin(a)*l*.8; c.move_to(x,y); c.curve_to(x+(ex-x)*.4-.9*s,y+(ey-y)*.6,ex,ey,ex,ey); c.curve_to(ex,ey,x+(ex-x)*.6+.9*s,y+(ey-y)*.4,x,y); c.set_source_rgb(*PK(q.choice(['#0f3a34','#15493c','#1d5a45']),q.choice(['#2a7d45','#3b9a50','#5cb85c']))); c.fill()
    def bloom(x,y,s,co):
        co=rgb(co); co=co if DAY else tuple(v*.82 for v in co)
        for k in range(5): a=k*math.tau/5+.3; c.arc(x+math.cos(a)*.95*s,y+math.sin(a)*.8*s,.85*s,0,7); c.set_source_rgb(*co); c.fill()
        c.arc(x,y,.5*s,0,7); c.set_source_rgb(*[v*.6 for v in co]); c.fill(); line([(x,y),(x+1.1*s,y-.9*s)],.3*s,rgb('#ffe27a'))
    for x in range(8,W,17):
        y=wall(x)+4.4; leafy(x,y,1); leafy(x+7,y+.4,.8); [bloom(x+q.uniform(-4.5,11),y-q.uniform(.6,3.4),q.uniform(.6,.95),q.choice(['#ff4f7b','#ff8a3d','#ffd23d','#ffffff','#ff6fb0'])) for _ in range(3)]
if KIND=='coliseum':
    for x in range(0,W,17): rect(x+1.2,wall(x)+2.4,14.6,7,rgb('#b79a70' if DAY else '#2e2636'),.55); line([(x+1.2,wall(x)+2.4),(x+15.8,wall(x)+2.4)],.35,rgb('#f7e4bd' if DAY else '#7b6876'))
if KIND=='summit':
    for x in np.arange(0,W,8.5): line([(x,wall(x)+.8),(x,126)],.5,PK('#3a2a28','#8d6238'),.7)
    curve(wall,1.6,PK('#8a5c3c','#c98d50'),1,.6); curve(wall,.5,PK('#d9a878','#ffe0ae'),1,-.1)
sys.argv=[sys.argv[0],sys.argv[1]+'/'+KIND+'-',sys.argv[2]]; tail=src[j:].replace("{sys.argv[1]}/{n}","{sys.argv[1]}{n}"); exec(tail)

if KIND=='summit' and DAY: open(HERE+'/pines.txt','w').write(str(PINES))
