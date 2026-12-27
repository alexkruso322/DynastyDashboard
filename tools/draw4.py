# Draws Chicago, New York, Pyramids, Future and the reworked Dome with the same pieces as the others. usage: python3 draw4.py <folder> <night|day> <chicago|newyork|pyramids|future|dome>. Original artwork.
import sys,os,textwrap
HERE=os.path.dirname(os.path.abspath(__file__)); s3=open(HERE+'/draw3.py').read()
exec(s3[s3.index('src=open'):s3.index("if KIND in('island'")].replace("}[KIND]",",'chicago':('#141a2e','#5d6470','#d9c9ae','#fff6e4'),'pyramids':('#2a1c22','#9a7245','#e0a860','#fff0cc'),'newyork':('#14182a','#4d525e','#d8b878','#ffefc8'),'future':('#0a1030','#5d7391','#8fd8ff','#ffffff')}[KIND]").replace("'dome':('#0a1838','#2f4f86','#b9d3ff','#ffffff')","'dome':('#101a34','#36527f','#ffe2b0','#ffffff')"))
PKH=lambda n,d:d if DAY else n
exec(textwrap.dedent(s3[s3.index('    def palm('):s3.index('    FAR=[')]))
def cv(f,w,col,a=1,x0=-9,x1=W+9,st=2): c.move_to(x0,f(x0)); [c.line_to(x,f(x)) for x in np.arange(x0+st,x1+st/2,st)]; c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
def dot(x,y,r_,col,a=1): c.arc(x,y,r_,0,7); c.set_source_rgba(*col,a); c.fill()
LAMP=[(1,.84,.5),(1,.93,.74),(.72,.86,1),(1,.72,.42)]
if KIND in('chicago','newyork'):
    HZ=79
    haze=(.74,.86,.95) if DAY else (.30,.26,.50)
    def windows(x,y0,w,y1,r,dx=1.95,dy=2.6,a=1,glassy=False,bands=False):
        y=y0
        while y<y1-1:
            if bands: rect(x,y,w,1.2,(.25,.36,.48) if DAY else (.06,.10,.24),.55*a)
            xx=x
            while xx<x+w-.7:
                if DAY: (not bands) and rect(xx,y,1.05,1.45,(.88,.96,1) if glassy else (.22,.32,.44),(.35+.35*r.random() if glassy else .6)*a)
                elif r.random()<.55: rect(xx,y,1.05,1.45,r.choice(LAMP),r.uniform(.55,1)*a)
                xx+=dx
            y+=dy
    def tw(x,w,h,col,r,lay=2,kind='',glassy=False,**k):   # lit front, shaded side, windows, sitting on the shore
        hz=(.66,.34,0)[lay]; col=tuple(v+(f-v)*hz for v,f in zip(rgb(col) if isinstance(col,str) else col,haze)); sd=tuple(v*.66 for v in col) if lay==2 else tuple(v*.8+f*.02 for v,f in zip(col,haze)); t=HZ-h; f=w*.74
        rect(x,t,f,h+1,col); rect(x+f,t,w-f,h+1,sd); windows(x+.9,t+2,f-1.4,HZ,r,a=1-hz*.8,glassy=glassy,**k); windows(x+f+.5,t+2,w-f-.8,HZ,r,a=(.5 if DAY else .6)*(1-hz*.8),glassy=False,**k); rect(x,t,.55,h,(1,1,1),.4 if DAY else .18); rect(x,t,f,.55,(1,1,1),.45 if DAY else .22)
        if kind=='set': tw(x+w*.18,w*.64,h+r.uniform(5,9),col if 0 else tuple(col),r,2 if lay==2 else 2)
        if kind=='peak': poly([(x,t),(x+f,t-w*.75),(x+w,t)],col); poly([(x+f,t-w*.75),(x+w,t),(x+f,t)],sd)
        if kind=='mast': line([(x+w*.45,t),(x+w*.45,t-8)],.55,sd)
        return col,sd
    STN=['#d8c5a4','#c9ab86','#b98d6e','#e3d6c0','#a9b4c0','#9aa8b8'] if DAY else ['#1a2750','#22305c','#16224a','#28376a']; GLS=['#5f8fb8','#6fa3c4','#4f7ea8','#83b2cc'] if DAY else ['#14234d','#182a5a','#1c2f63']
if KIND=='chicago':
    lowT=lv(89.5,78); clubT=lv(83,69); ribT=lv(79,64); upT=lv(45,31); eb=lv(43,29); et=lv(19,7); X0=296; r=random.Random(31); HZ=79
    if not DAY: c.rectangle(280,2,530,80); c.set_source(lg(0,8,0,80,(0,(.35,.45,.9),0),(1,(1,.62,.36),.5))); c.fill()
    for lay,(h0,h1) in enumerate(((16,38),(14,36))):
        x=286
        while x<802:
            w=r.uniform(7,13); m=x+w/2; k=1.15-.55*(abs(m-548)/250)**1.5; k*=.42 if 584<m<626 else 1; g=r.random()<.45; tw(x,w,max(8,r.uniform(h0,h1)*k),r.choice(GLS if g else STN),r,lay,r.choice(['','','','peak','mast']),g); x+=w+r.uniform(-.4,1.2)
        c.rectangle(280,6,530,HZ-4); c.set_source(lg(0,8,0,HZ,(0,haze,0),(1,haze,(.30,.20)[lay]))); c.fill()
    for x,w,h,co,kd,g in((312,13,20,2,'',0),(330,11,28,0,'mast',1),(346,14,22,1,'',0),(364,11,33,4,'',0),(380,13,26,1,'',1),(398,12,36,3,'peak',0),(415,13,30,2,'',1),(433,11,40,0,'',0),(448,14,29,4,'',0),(496,12,29,2,'',1),(507,9,22,3,'',0),(655,11,24,0,'',0),(678,12,31,1,'peak',1),(690,9,24,3,'',0),(700,12,20,1,'',0),(716,14,26,3,'',1),(735,12,18,2,'',0),(750,13,24,4,'mast',0),(766,12,17,1,'',1)): tw(x,w,h,(GLS if g else STN)[co%len(GLS if g else STN)],r,2,kd,bool(g))
    BK,BK2,BL=[rgb(k) for k in (('#262b35','#12151c','#5a6474') if DAY else ('#0a0e1e','#050812','#33456f'))]; WH=PK('#9fb0d8','#f3f6fa')
    # a tall white tower ruled with thin uprights, a glass one with rounded shoulders and a spire, and one whose top is sliced on a slant
    rect(518,26,10.5,54,PK('#4a5a86','#f1f1ec')); rect(528.5,26,3.6,54,PK('#2c3a62','#b9bec4')); [rect(518.7+k*1.5,27.4,.62,52,PK('#1b2850','#9fb0bf'),.9) for k in range(7)]; (not DAY) and windows(518.7,28,10,79,r,1.5,2.4,.9); rect(518,26,10.5,1.5,PK('#ffd98a','#ffffff'))
    for x,w,t in((570,17,46),(571.6,14.6,34),(573.8,10.6,23)): c.move_to(x,80); c.line_to(x,t+3); c.curve_to(x,t,x,t,x+3,t); c.line_to(x+w-3,t); c.curve_to(x+w,t,x+w,t,x+w,t+3); c.line_to(x+w,80); c.close_path(); c.set_source(lg(x,0,x+w,0,(0,PKH('#33508f','#cfe8f6'),1),(.35,PKH('#1d3268','#8fbfdc'),1),(1,PKH('#0f1c42','#3f739c'),1))); c.fill(); [rect(x+.4,y,w-.8,.45,(1,1,1),.4 if DAY else .10) for y in np.arange(t+3,79,2)]; (not DAY) and windows(x+1,t+3,w-2,79,r,1.95,2,.8)
    line([(579,23),(579,9)],.8,WH); dot(579,8.6,.7,(1,.35,.38) if not DAY else (1,1,1))
    poly([(664,80),(664,44),(670.5,34),(677,46),(677,80)],PK('#22356a','#a9c6da')); poly([(670.5,34),(677,46),(677,80),(672.5,80)],PK('#142250','#6d93b0')); poly([(664.6,44.4),(670.5,35.2),(676.2,46),(671,50)],PK('#ffe3a4','#f4fbff'),.85); [rect(664.5,y,12,.5,(1,1,1),.4) for y in np.arange(52,79,2.4)] if DAY else windows(665,52,11,79,r)
    # the tall black tower: bundled square tubes that stop at different heights, with two white masts
    for x,w,t in((464,5,46),(468.8,9.6,15.5),(478.4,4.9,29)):
        rect(x,t,w,HZ+1-t,BK); rect(x,t,.6,HZ-t,BL,.9); rect(x,t,w,.6,BL); 
        for k in np.arange(x+1.3,x+w-.3,1.5): rect(k,t+1.2,.7,HZ-t-1.5,PK('#141c38','#46505f'),.85)
        if not DAY: windows(x+.9,t+2.4,w-1.2,HZ,r,1.5,2.1,.95)
        for y in(17.2,30.6,47.6,62): y>t and rect(x,y,w,1.7,BK2)
    poly([(483.3,29),(485.7,30.1),(485.7,80),(483.3,80)],BK2); poly([(478.4,15.5),(480,16.4),(480,29),(478.4,29)],BK2)
    for x in(471.2,476): rect(x-.95,13.2,1.9,2.4,WH); rect(x-.5,6.6,1,7,WH); rect(x-.26,1.4,.56,6,WH); dot(x,1.6,.75,(1,.3,.34) if not DAY else (.95,.3,.3)); (not DAY) and rgl(x,1.8,5,(1,.3,.3),.7)
    if not DAY: rect(468.8,15.8,9.6,.9,(1,.95,.85))
    # the dark tapered tower with crossed braces
    TX=lambda y,s:639+s*(6.2+5.4*(y-29)/50); poly([(TX(29,-1),29),(TX(29,1),29),(TX(80,1),80),(TX(80,-1),80)],BK); poly([(TX(29,1)-1.9,29),(TX(29,1),29),(TX(80,1),80),(TX(80,1)-3.2,80)],BK2)
    for y in np.arange(31,79,1.7): rect(TX(y,-1)+.6,y,TX(y,1)-TX(y,-1)-3,.7,PK('#141c38','#4c5665'),.8)
    if not DAY:
        for y in np.arange(31.5,78,2.1): [r.random()<.55 and rect(xx,y,1,1.3,r.choice(LAMP),r.uniform(.5,.95)) for xx in np.arange(TX(y,-1)+1,TX(y,1)-3.4,1.7)]
    br=[29,37.5,46.5,56,66,77]; BC=PK('#8fa4d6','#aeb9c8')
    for a,b in zip(br,br[1:]): R1=lambda y:TX(y,1)-2.4; line([(TX(a,-1),a),(R1(b),b)],.75,BC); line([(R1(a),a),(TX(b,-1),b)],.75,BC); line([(TX(b,-1),b),(R1(b),b)],.5,BC,.8)
    line([(TX(29,-1),29),(TX(80,-1),80)],.6,BL); rect(633,29,12,1.4,WH if DAY else (1,.96,.88)); rect(634,26.6,10,2.4,BK)
    for x in(636,642): rect(x-.7,17,1.4,9.8,WH); rect(x-.3,10.5,.6,7,WH); dot(x,10.6,.7,(1,.3,.34)); (not DAY) and rgl(x,10.8,4.4,(1,.3,.3),.7)
    # twin round towers with scalloped balconies all the way up
    for cx,t in((543.5,48),(557.5,48)):
        w=5.6; rect(cx-w+.6,t,2*w-1.2,32,PK('#1a2142','#8d8273')); rect(cx-1.8,t-3.6,3.6,4,PK('#4a5888','#cfc7b8')); 
        for y in np.arange(t+1,69.5,1.85):
            for k,u in enumerate((-.80,-.45,0,.45,.80)): ww=1.75*(1-.32*abs(u)); L_=(1.0,.97,.88,.70,.52)[k]; c.save(); c.translate(cx+u*w,y); c.scale(ww,.95); c.arc(0,0,1,0,math.pi); c.close_path(); c.restore(); c.set_source_rgb(*[v*L_ for v in PK('#7787b8','#f2ead9')]); c.fill()
            if not DAY: [r.random()<.62 and rect(cx+u*w-.6,y-.95,1.2,.85,r.choice(LAMP),.95) for u in(-.6,-.2,.25,.65)]
        for y in np.arange(70,79.5,1.35): rect(cx-w,y,2*w,.8,PK('#6a79a8','#e4dccb')); rect(cx+w*.35,y,w*.65,.8,(0,0,0),.28)
        rect(cx-w-.2,t-.2,2*w+.4,1.1,PK('#8c9cd0','#fff8ea'))
    # green shore, then the lake with the towers' light shivering in it
    for x in np.arange(284,806,3.4): dot(x+r.uniform(-1,1),HZ-.3+r.uniform(-.5,.5),r.uniform(1.4,2.4),PK(r.choice(['#0f3327','#123b2b','#0d2c25']),r.choice(['#3f7d45','#4d8a4a','#35703e'])))
    c.rectangle(280,HZ+.4,530,13); g=C.LinearGradient(0,HZ,0,91); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in((0,'#1c2c60','#3f93c8'),(.5,'#13204c','#2f86c4'),(1,'#0c1738','#5fb8dd'))]; c.set_source(g); c.fill(); rect(280,HZ+.3,530,.7,PK('#6a78a8','#e8e2d2'))
    for _ in range(620): u=r.random(); y=HZ+1.4+u*9.5; rect(r.uniform(284,804),y,r.uniform(1.4,5)*(1+u),.28+.2*u,PK(r.choice(['#3b4f8c','#0a1230','#5a6fb0']),r.choice(['#bfe6f7','#1f6fa8','#ffffff','#2a7fb8'])),r.uniform(.25,.7))
    if not DAY:
        for x in [467,471,474,478,482,524,543,557,578,634,639,644,670]+[r.uniform(300,790) for _ in range(46)]:
            co=r.choice(LAMP); [rect(x-1.1+r.uniform(-.7,.7),HZ+1.2+k*1.05,r.uniform(1.2,2.8),.45,co,(.85-.08*k)*r.uniform(.5,1)) for k in range(9)]
    # the pier and its wheel
    rect(574,81.2,64,1.3,PK('#5a6796','#e9e3d6')); rect(574,82.5,64,.7,PK('#141d40','#5f6f80')); [rect(x,82.8,.8,2,PK('#0b1230','#51616f')) for x in range(576,638,5)]
    rect(576,76.9,15,4.5,PK('#6d4a4a','#c56f55')); [rect(577+k*2.4,78.2,1.3,1.7,PK('#ffd98a','#f7efe2')) for k in range(6)]; poly([(575,77.1),(583.5,74.4),(592,77.1)],PK('#3a4470','#8fa6b8')); rect(617,77,18,4.4,PK('#4c5a8c','#f1ece0')); [rect(618+k*2.6,78.3,1.4,1.7,PK('#ffe2a4','#6d93b0')) for k in range(6)]; c.arc(630.5,77.2,3.9,math.pi,0); c.close_path(); c.set_source_rgb(*PK('#6d7fb8','#7fb59a')); c.fill(); line([(630.5,73.4),(630.5,70.6)],.4,WH)
    wx,wy,R_=607,65.4,13
    if not DAY: rgl(wx,wy,22,(.55,.75,1),.55)
    line([(wx-7.5,81.4),(wx,wy),(wx+7.5,81.4)],1.2,PK('#6d8fc6','#ffffff'))
    for k in range(20): a=k*math.pi/10; line([(wx,wy),(wx+R_*math.cos(a),wy+R_*math.sin(a))],.28,PK('#8fbcff','#ffffff'),.95)
    for q,w_ in((R_,.95),(R_-1.7,.4)): c.arc(wx,wy,q,0,7); c.set_line_width(w_); c.set_source_rgb(*PK('#b9d6ff','#ffffff')); c.stroke()
    for k in range(20): a=k*math.pi/10; x,y=wx+(R_+.7)*math.cos(a),wy+(R_+.7)*math.sin(a); rect(x-.95,y-.6,1.9,1.9,PK('#7fb4ff','#2f62b8')); (not DAY) and dot(x,y,.55,(1,1,1))
    def sail(x,y,s,m=1):
        c.save(); c.translate(x,y); c.scale(s*m,s); poly([(-5,0),(5,0),(6.4,-1.6),(-5.6,-1.6)],PK('#8794c4','#ffffff')); rect(-5.4,-.9,11.4,.5,PK('#c9566a','#d1453c')); line([(-.4,-1.6),(-.4,-15)],.4,PK('#6d7bb0','#7a838e')); c.move_to(-1,-2.2); c.curve_to(-1.4,-8,-1,-12,-.7,-14.6); c.curve_to(-3.6,-9,-5,-5,-5.8,-2.4); c.close_path(); c.set_source_rgb(*PK('#8f9cc8','#e9edf2')); c.fill(); c.move_to(0,-2.2); c.line_to(0,-14.6); c.curve_to(3,-10.6,5.6,-6,6.4,-2.4); c.close_path(); c.set_source_rgb(*PK('#c9d3f0','#ffffff')); c.fill(); c.restore()
    for a in((342,84,.55,1),(400,86,.78,-1),(452,83,.42,1),(518,87.2,.86,1),(557,83.6,.46,-1),(668,86.6,.7,1),(744,85.4,.7,-1)): sail(*a)
    # two stone grandstands: a row of fluted columns against the sky along the top, a square tower at the open end
    S1,S2,S3,S4=[rgb(k) for k in (('#fff8e8','#ddd2bd','#b3a68e','#7c715f') if DAY else ('#c9bfd0','#6d6a8c','#3c3f66','#1c2146'))]
    def shaft(x,w,y0,y1,dim=1):
        c.rectangle(x-w,y0,2*w,y1-y0); c.set_source(lg(x-w,0,x+w,0,(0,tuple(v*dim for v in S2),1),(.3,tuple(v*dim for v in S1),1),(.65,tuple(v*dim for v in S2),1),(1,tuple(v*dim for v in S4),1))); c.fill(); [line([(x+d*w,y0),(x+d*w,y1)],.17,S4,.5) for d in(-.6,-.2,.2,.6)]
    for s,X in sides:
        region([(X(-20),-5),(X(X0),-5),(X(X0),lowT(X0)+1),(X(-20),140)])
        for q in range(0,20): x=X(7+q*17+5); shaft(x,1.3,et(x)+4,eb(x),.62)     # back row, in shade
        band(lambda x:et(x)+3.6,lambda x:et(x)+5.4,S4)
        if not DAY: [rgl(X(7+q*17+8),eb(7)-0 if 0 else eb(X(7+q*17+8))-3,13,(1,.78,.42),.55) for q in range(19)]
        for q in range(0,20): x=X(7+q*17); t=et(x)+4.6; b=eb(x); shaft(x,2.0,t+1.6,b-1.4); rect(x-3.1,b-1.6,6.2,1.7,S2); rect(x-3.1,b-1.6,6.2,.45,S1); poly([(x-2,t+2.6),(x+2,t+2.6),(x+3.2,t+1),(x-3.2,t+1)],S1); rect(x-3.4,t,6.8,1.2,S2)
        band(lambda x:et(x)-1.6,lambda x:et(x)+4.7,S2,1,4); cv(lambda x:et(x)+1.6,.35,S4,.8); [rect(x,et(x)+2.1,1.4,1.9,S3) or rect(x,et(x)+2.1,.4,1.9,S1) for x in np.arange(0,W,5.65)]; cv(lambda x:et(x)-1.8,1.5,S1); cv(lambda x:et(x)-.6,.5,S4,.55); cv(lambda x:et(x)+4.7,.6,S4,.7)
        band(lambda x:eb(x)-.4,upT,S2); cv(lambda x:eb(x)-.3,.6,S1)
        deck(ribT,upT,14,2.4,*((1.02,.76) if DAY else (1.05,.62)),3 if s>0 else 4); tunnels(ribT,upT,.14,.34,0,2.6); tunnels(ribT,upT,.58,.78,34,2.4); shade(upT,ribT,[(0,.22),(.3,.05),(1,0)])
        glass(clubT,lowT,9.4,11 if s>0 else 12); band(ribT,clubT,PK('#0a0d1c','#2a2c33')); curve(ribT,.6,S1,.9,-.3); c.restore()
        e=sorted((X(X0-17),X(X0+3))); a,b=e; t=et(X0)-6; bt=lowT(X0)+1; rect(a,t,b-a,bt-t,S2); rect(a if s<0 else b-5,t,5,bt-t,S3 if s>0 else S1,.9 if s>0 else .5); q=random.Random(5)
        y=t+3.4
        while y<bt: line([(a,y),(b,y)],.25,S4,.6); [line([(xx,y),(xx,min(bt,y+4.4))],.22,S4,.5) for xx in np.arange(a+(2 if int(y)%2 else 5),b,6)]; y+=4.4
        rect(a-1.6,t-1.4,b-a+3.2,2.4,S1); rect(a-1.6,t+1,b-a+3.2,.6,S4,.6); rect(a+1.5,t-3.4,b-a-3,2.2,S2); rect(a+1.5,t-3.4,b-a-3,.5,S1)
        m=(a+b)/2; [rect(m-1.9,yy,3.8,7.4,PK('#ffcf80','#4a5568')) or rect(m-2.6,yy-.9,5.2,.9,S1) or line([(m,yy),(m,yy+7.4)],.3,S4) for yy in(t+8,t+22)]; (not DAY) and [rgl(m,yy+4,9,(1,.75,.4),.5) for yy in(t+8,t+22)]
    deck(wall,lowT,11,2.75,*((1.08,.78) if DAY else (1.18,.64)),5); tunnels(wall,lowT,.42,.68,0,3.0); region([(-20,0),(X0,0),(X0+12,140),(-20,140)]); shade(lowT,wall,[(0,.55),(.22,.24),(.6,.03),(1,0)]); c.restore(); region([(1108,0),(W-X0,0),(W-X0-12,140),(1108,140)]); shade(lowT,wall,[(0,.55),(.22,.24),(.6,.03),(1,0)]); c.restore()
    curve(lowT,2.2,S2,1,-.3); curve(lowT,.7,S1,1,-1.4); curve(lowT,.4,S4,.7,.9)
    for x in(60,148,236,852,940,1028): line([(x,et(x)-2),(x,et(x)-14)],.6,PK('#c9d3e4','#f3f6fa'))
    for x in(104,192,896,984): bank(x,et(x)-8,6,2,pole=et(x)-2)
elif KIND=='newyork':
    lowT=lv(89.5,78); clubT=lv(83,69); ribT=lv(79,64); upT=lv(44,30); et=lv(21,9); X0=292; r=random.Random(44)
    if not DAY: c.rectangle(280,2,530,80); c.set_source(lg(0,8,0,80,(0,(.40,.40,.9),0),(1,(1,.58,.34),.55))); c.fill()
    for lay,(h0,h1) in enumerate(((22,46),(18,42))):
        x=280
        while x<808:
            w=r.uniform(6,11.5); m=x+w/2; k=.62+.5*math.exp(-((m-498)/46)**2)+.55*math.exp(-((m-580)/52)**2); k*=.62 if m>650 else .75 if m<440 else 1; g=r.random()<.4; tw(x,w,max(9,r.uniform(h0,h1)*k),r.choice(GLS if g else STN),r,lay,r.choice(['','','peak','mast','']),g); x+=w+r.uniform(-.5,.9)
        c.rectangle(280,6,530,HZ-4); c.set_source(lg(0,8,0,HZ,(0,haze,0),(1,haze,(.30,.20)[lay]))); c.fill()
    for x,w,h,co,kd,g in((306,12,15,2,'',0),(320,10,20,1,'',0),(333,12,17,3,'',1),(348,11,24,0,'mast',0),(362,12,19,1,'',1),(377,10,27,3,'peak',0),(390,12,21,2,'',0),(404,11,29,0,'',1),(418,11,24,4,'',0),(462,9,30,1,'',0),(473,10,37,3,'peak',0),(505,11,41,2,'',1),(517,9,34,0,'peak',0),(527,8,29,2,'',0),(558,9,36,1,'',1),(567,8,31,2,'',0),(593,10,33,3,'',0),(613,8,28,1,'',0),(637,11,30,0,'mast',1),(650,12,22,2,'',0),(664,10,26,3,'',1),(677,12,19,1,'',0),(692,11,24,0,'peak',0),(706,12,17,2,'',0),(720,10,21,4,'',1),(733,12,16,1,'',0),(748,11,20,3,'',0),(762,12,15,2,'',0),(777,11,18,0,'',1)): tw(x,w,h,(GLS if g else STN)[co%len(GLS if g else STN)],r,2,kd,bool(g))
    A1,A2,A3,A4=[rgb(k) for k in (('#f4ead6','#d9ccb2','#a3957c','#6d6250') if DAY else ('#7483b8','#39467c','#1f2852','#121838'))]; WH=PK('#a9bbe4','#f3f6fa'); GO=PK('#ffd68a','#e7c46a')
    def slab(x,w,t,b,dx=1.7,seed=1):   # a stone tower ruled with uprights, sunlit on the left
        q=random.Random(seed); f=w*.76; rect(x,t,w,b-t,A2); rect(x,t,f,b-t,A1 if DAY else A2); rect(x+f,t,w-f,b-t,A3)
        for k in np.arange(x+.8,x+w-.5,dx): rect(k,t+1,.72,b-t-1,PK('#141b40','#8c98a6') if k<x+f else PK('#0d1330','#6a7482'),.85)
        if not DAY:
            for k in np.arange(x+.8,x+w-.5,dx): [q.random()<.60 and rect(k,y,.8,1.15,q.choice(LAMP),q.uniform(.6,1)*(1 if k<x+f else .7)) for y in np.arange(t+1.6,b-1,1.95)]
        rect(x,t,w,.6,(1,1,1),.6 if DAY else .28); rect(x,t,.5,b-t,(1,1,1),.55 if DAY else .22)
    # the tallest downtown: a glass shaft whose edges fold in as it rises, with a long spire
    x,w,t,b=484.5,15,17.5,80; cx=x+w/2
    c.move_to(x,b); c.line_to(x,b-8); c.line_to(x+2.4,t); c.line_to(x+w-2.4,t); c.line_to(x+w,b-8); c.line_to(x+w,b); c.close_path(); c.set_source(lg(x,0,x+w,0,(0,PKH('#33508f','#bfe0f2'),1),(.5,PKH('#22397a','#8cc0de'),1),(1,PKH('#0f1c42','#3f7aa4'),1))); c.fill()
    poly([(x,b-8),(x+2.4,t),(cx,b-8)],PK('#4a6ab0','#e2f3fb'),.75); poly([(x+w,b-8),(x+w-2.4,t),(cx,b-8)],PK('#101b42','#3a7099'),.8); poly([(x+2.4,t),(x+w-2.4,t),(cx,b-8)],PK('#2a4488','#a3d0e8'),.9)
    [rect(x+.6+2.0*(1-(y-t)/(b-t)),y,w-1.2-4.0*(1-(y-t)/(b-t)),.35,(1,1,1),.38 if DAY else .10) for y in np.arange(t+2,b-1,1.9)]
    if not DAY: [r.random()<.5 and rect(xx,y,1.05,1.1,r.choice(LAMP),r.uniform(.5,.95)) for y in np.arange(t+2.4,b-2,2.1) for xx in np.arange(x+2.6,x+w-3,1.8)]
    rect(x+2.2,t-1.4,w-4.4,1.6,WH); c.arc(cx,t-1.6,2.6,math.pi,0); c.set_line_width(.7); c.set_source_rgb(*WH); c.stroke(); poly([(cx-.75,t-1.5),(cx+.75,t-1.5),(cx+.18,1.6),(cx-.18,1.6)],WH); dot(cx,1.8,.7,(1,.35,.38) if not DAY else (1,1,1)); (not DAY) and rgl(cx,2.4,6,(.8,.9,1),.8)
    # Midtown's great stepped tower with its lit crown and mast
    slab(534,23,62,80,1.75,3); slab(536.2,18.6,50,62.4,1.75,4); slab(538.6,13.8,25,50.4,1.75,5); slab(540.4,10.2,21.4,25.4,1.75,6)
    CR=(1,.93,.80) if not DAY else (.93,.90,.84); rect(541.6,18.4,7.8,3.2,CR if not DAY else A1); [rect(542.2+k*1.75,18.9,.8,2.6,PK('#fff6dc','#8c98a6')) for k in range(4)]; rect(543.2,13.6,4.6,5,A2 if DAY else CR); [rect(543.9+k*1.3,14.2,.6,4.2,PK('#ffffff','#7f8b99')) for k in range(3)]; rect(543.2,13.6,.6,5,(1,1,1),.6); poly([(543.6,13.7),(547.4,13.7),(546.3,11.4),(544.7,11.4)],WH); poly([(544.8,11.5),(546.2,11.5),(545.7,3.6),(545.3,3.6)],WH); dot(545.5,3.6,.65,(1,.3,.34)); 
    if not DAY: rgl(545.5,17,15,(1,.86,.62),.6); rgl(545.5,3.8,4.6,(1,.3,.3),.8)
    # the Deco one: rayed arches of steel narrowing to a needle
    slab(576,14.6,58,80,1.6,7); slab(577.8,11,38.6,58.4,1.6,8); cx=583.3; ST1,ST2,ST3=PK('#dfe8ff','#f4f8fc'),PK('#8fa2d6','#b7c4d2'),PK('#4c5c94','#76879a')
    for q_ in(-1,1): poly([(cx+q_*5.6,39.6),(cx+q_*8,38.6),(cx+q_*5.4,37.8)],ST2)
    for k,(hw,y,hh) in enumerate(((5.3,38.8,8.4),(4.4,35.4,8.4),(3.5,31.8,8.0),(2.6,28.2,7.4),(1.75,24.6,6.6))):
        c.move_to(cx-hw,y); c.curve_to(cx-hw,y-hh*.75,cx-hw*.35,y-hh,cx,y-hh); c.curve_to(cx+hw*.35,y-hh,cx+hw,y-hh*.75,cx+hw,y); c.close_path(); c.set_source(lg(cx-hw,0,cx+hw,0,(0,ST1,1),(.55,ST2,1),(1,ST3,1))); c.fill_preserve(); c.set_line_width(.35); c.set_source_rgb(*ST3); c.stroke()
        for a_ in(-62,-31,0,31,62):
            an=math.radians(a_); ex,ey=cx+math.sin(an)*hw*.82,y-hh*.12-math.cos(an)*hh*.66; poly([(ex-.42*math.cos(an),ey+.95),(ex+math.sin(an)*.5,ey-.75),(ex+.42*math.cos(an),ey+.95)],(1,.93,.68) if not DAY else (.36,.46,.56))
    poly([(cx-.9,19.4),(cx+.9,19.4),(cx+.12,6.4),(cx-.12,6.4)],ST1); (not DAY) and rgl(cx,30,13,(1,.92,.75),.5)
    # a pencil-thin tower with a grid of square windows, and one with a slanted roof
    rect(605,20,4.4,60,PK('#46548a','#f3f1ea')); rect(609.4,20,1.8,60,PK('#29356a','#c3c2ba')); [rect(605.5+k*1.35,y,.9,.95,(r.choice(LAMP) if r.random()<.6 else (.08,.11,.26)) if not DAY else (.42,.53,.63),.95) for y in np.arange(21,79,1.7) for k in range(3)]
    poly([(622,80),(622,33),(633,42),(633,80)],PK('#3a4a86','#eef2f5')); poly([(630.6,40),(633,42),(633,80),(630.6,80)],PK('#1f2a5a','#b6c1cb')); [rect(622.5,y,8,.75,PK('#101838','#7f9db4'),.8) for y in np.arange(43.5,79,1.9)]; (not DAY) and windows(622.8,43.4,8,79,r,1.6,1.9,.9); line([(622,33),(633,42)],.7,WH)
    # shoreline trees, then the harbor
    for x in np.arange(284,806,3.2): dot(x+r.uniform(-1,1),HZ-.2+r.uniform(-.5,.5),r.uniform(1.3,2.2),PK(r.choice(['#0f3327','#123b2b','#0d2c25']),r.choice(['#3f7d45','#4d8a4a','#35703e'])))
    c.rectangle(280,HZ+.4,530,13); g=C.LinearGradient(0,HZ,0,91); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in((0,'#232c60','#4f8fb4'),(.5,'#151f48','#3a7ca6'),(1,'#0d1636','#6fb2cc'))]; c.set_source(g); c.fill(); rect(280,HZ+.3,530,.7,PK('#6a78a8','#d9d3c4'))
    for _ in range(620): u=r.random(); y=HZ+1.4+u*9.5; rect(r.uniform(284,804),y,r.uniform(1.4,5)*(1+u),.28+.2*u,PK(r.choice(['#3b4f8c','#0a1230','#5a6fb0']),r.choice(['#c9e4ee','#2a6a94','#ffffff','#3a7ca6'])),r.uniform(.25,.7))
    if not DAY:
        for x in [488,492,496,540,545,550,582,586,607,626]*2+[r.uniform(300,790) for _ in range(60)]: co=r.choice(LAMP); [rect(x-1.1+r.uniform(-.9,.9),HZ+1.2+k*1.05,r.uniform(1.2,2.8),.45,co,(.85-.08*k)*r.uniform(.5,1)) for k in range(9)]
    # the Brooklyn Bridge: two granite towers with paired pointed arches, a web of cables and a long deck
    G1,G2,G3=[rgb(k) for k in (('#d8bf9c','#b3946e','#7c6246') if DAY else ('#a08a90','#5f5068','#352d48'))]; dk=77.4; T1,T2=655,744
    def cab(x):
        if x<T1: return dk-1-22*((x-609)/(T1-609))**1.7 if x>609 else dk
        if x<=T2: return 55+19.5*(1-((x-(T1+T2)/2)/((T2-T1)/2))**2)
        return dk-1-22*max(0,1-(x-T2)/54)**1.7
    for x in np.arange(613,798,2.6): (abs(x-T1)>4 and abs(x-T2)>4) and line([(x,cab(x)),(x,dk)],.24,PK('#8f9cc8','#6b6f78'),.9)
    for T_ in(T1,T2):
        for d in range(6,40,6):
            for sg in(-1,1): x=T_+sg*d; 611<x<796 and line([(T_,54.6),(x,dk)],.24,PK('#8f9cc8','#6b6f78'),.75)
    for o_ in(0,.9): c.move_to(609,dk); [c.line_to(x,cab(x)+o_) for x in np.arange(610,799,1)]; c.set_line_width(.6); c.set_source_rgb(*PK('#c3cdec','#54565e')); c.stroke()
    for x in(T1,T2):
        rect(x-5.2,53.6,10.4,33.4,G1); rect(x+2.2,53.6,3,33.4,G2); rect(x-6.2,52,12.4,2,G1); rect(x-6.2,53.6,12.4,.6,G3); rect(x-6.4,77,12.8,2.6,G2); rect(x-6.4,83.6,12.8,3.4,G3); q=random.Random(int(x))
        for y in np.arange(55.6,84,1.7): rect(x-5.2,y,10.4,.2,G3,.55); [rect(x-5.2+q.uniform(0,9),y,.2,1.7,G3,.5) for _ in range(3)]
        for d in(-2.35,2.35):
            c.move_to(x+d-1.55,77); c.line_to(x+d-1.55,63); c.curve_to(x+d-1.5,60.4,x+d-.5,59,x+d,58); c.curve_to(x+d+.5,59,x+d+1.5,60.4,x+d+1.55,63); c.line_to(x+d+1.55,77); c.close_path(); c.set_source_rgb(*PK('#2a2a5c','#a9cbe2')); c.fill_preserve(); c.set_line_width(.35); c.set_source_rgb(*G3); c.stroke()
        rect(x-5.2,53.6,.6,33.4,(1,1,1),.35); (not DAY) and rgl(x,80,13,(1,.75,.42),.55)
    rect(599,dk,203,1.6,PK('#8a7f9c','#8d7558')); rect(599,dk+1.6,203,.7,G3); [line([(x,dk+1.5),(x+1.7,dk+.1),(x+3.4,dk+1.5)],.22,G3,.8) for x in np.arange(599,800,3.4)]; [rect(x,dk+1.6,2,6.2,G2) for x in(601,609,617,786,794)]
    if not DAY: [ (dot(x,dk-1.2,.55,(1,.87,.55)),rgl(x,dk-1.2,2.6,(1,.8,.45),.6)) for x in range(603,800,8)]; [dot(x,cab(x),.38,(1,.95,.82)) for x in np.arange(613,798,5.2) if abs(x-T1)>5 and abs(x-T2)>5]
    # Lady Liberty on her island
    x,b=446,84.6; V1,V2,V3=[rgb(k) for k in (('#a9dcc6','#74b59e','#467f70') if DAY else ('#a8e0cc','#5b9a92','#2c5560'))]
    if not DAY: rgl(x,62,27,(.55,.95,.85),.42); rgl(x,83,20,(1,.8,.5),.5)
    c.save(); c.translate(x,b+.8); c.scale(1,.12); c.arc(0,0,19,0,7); c.restore(); c.set_source_rgb(*PK('#1c4034','#5b9152')); c.fill(); [dot(x+d,b-.6,1.5,PK('#12382c','#3f7d45')) for d in(-16,-14,-11.6,11.6,14,16)]
    rect(x-10,b-3.2,20,3.2,G2); rect(x-10,b-3.2,20,.6,G1); poly([(x-5.4,b-3.2),(x+5.4,b-3.2),(x+4.2,b-7),(x-4.2,b-7)],G1); poly([(x+1.4,b-3.2),(x+5.4,b-3.2),(x+4.2,b-7),(x+1.2,b-7)],G2); rect(x-3.4,b-16,6.8,9,G1); rect(x+1.2,b-16,2.2,9,G2); rect(x-4.2,b-17,8.4,1.3,G1); [rect(x-2.4+k*1.7,b-13.4,.9,3.6,G3,.75) for k in range(3)]
    y=b-17; c.move_to(x-2.9,y); c.curve_to(x-3.4,y-7,x-2.7,y-12,x-2.4,y-15); c.curve_to(x-1.6,y-16.6,x+1.4,y-16.6,x+2.2,y-15); c.curve_to(x+3,y-10,x+3.3,y-5,x+3.1,y); c.close_path(); c.set_source(lg(x-3,0,x+3,0,(0,V1,1),(.5,V2,1),(1,V3,1))); c.fill()
    [line([(x+a_,y-14.4),(x+a_*1.35+.3,y-7),(x+a_*1.2,y)],.32,V3,.75) for a_ in(-1.3,-.3,.8,1.7)]; line([(x-2,y-14),(x+1.6,y-9.4),(x+2.6,y-3)],.5,V1,.9)
    line([(x-1.9,y-15),(x-3.4,y-19.4),(x-3.9,y-24)],1.35,V1); line([(x-1.3,y-15),(x-2.9,y-19.4),(x-3.5,y-24)],.4,V3,.7); rect(x-4.9,y-25.2,2.1,1.2,V2); poly([(x-4.5,y-25),(x-3.2,y-25),(x-3.5,y-27),(x-4.2,y-27)],GO); poly([(x-4.5,y-27),(x-3.85,y-30.4),(x-3.1,y-27)],PK('#ffe9a0','#ffc93d')); (not DAY) and rgl(x-3.9,y-27.6,8,(1,.82,.4),.95)
    poly([(x+1.5,y-14),(x+4.4,y-10.6),(x+3.6,y-9),(x+1.4,y-10.4)],V2); poly([(x+2.9,y-14.4),(x+4.7,y-13.6),(x+3.9,y-8.6),(x+2.3,y-9.4)],V1); line([(x+2.9,y-14.4),(x+2.3,y-9.4)],.3,V3)
    rect(x-.75,y-17.2,1.5,1.6,V2); c.arc(x,y-18.2,1.45,0,7); c.set_source_rgb(*V2); c.fill(); c.arc(x-.3,y-18.2,1.05,0,7); c.set_source_rgb(*V1); c.fill(); rect(x-1.6,y-19.6,3.2,.8,V1); [line([(x+math.sin(a_)*1.5,y-19.2-math.cos(a_)*.5),(x+math.sin(a_)*3.5,y-19.2-math.cos(a_)*2.7)],.38,V1) for a_ in np.linspace(-1.25,1.25,7)]
    # an orange harbor ferry, a tug and a few sails
    def ferry(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); O1,O2=PK('#c9702e','#ef8a34'),PK('#8a4a26','#b9601f'); poly([(-13,-2.4),(13,-2.4),(11.6,.4),(-11.6,.4)],O2); rect(-12,-5.4,24,3.2,O1); rect(-10,-8,20,2.7,O1); rect(-10,-8,20,.4,(1,1,1),.4); [rect(-10.8+k*2.2,-4.7,1.3,1.5,PK('#ffe2a4','#38506a')) for k in range(10)]; [rect(-8.8+k*2.2,-7.3,1.3,1.3,PK('#ffe2a4','#38506a')) for k in range(8)]; rect(-8.4,-10,2.8,2,PK('#a8b4d6','#ffffff')); rect(5.6,-10,2.8,2,PK('#a8b4d6','#ffffff')); rect(-1.4,-11.4,2.8,3.4,O2); rect(-1.4,-11.4,2.8,.8,PK('#141a30','#2b2f3a')); c.restore()
    ferry(524,86.8,.78)
    def sl(x,y,s,m=1): c.save(); c.translate(x,y); c.scale(s*m,s); poly([(-5,0),(5,0),(6.2,-1.4),(-5.4,-1.4)],PK('#8794c4','#ffffff')); line([(-.4,-1.4),(-.4,-14)],.4,PK('#6d7bb0','#7a838e')); poly([(-1,-2.2),(-.8,-13.4),(-5.4,-2.4)],PK('#8f9cc8','#e9edf2')); poly([(0,-2.2),(0,-13.6),(6,-2.4)],PK('#c9d3f0','#ffffff')); c.restore()
    for a in((336,85.6,.6,1),(392,84,.44,-1),(584,85.4,.5,1),(700,86,.6,-1)): sl(*a)
    # the stands: a Deco wall of limestone piers and tall bronze windows, gilded fans along the top, a stepped tower at each open end
    S1,S2,S3,S4=[rgb(k) for k in (('#fbf1dc','#e0d0b0','#af9b78','#6f6048') if DAY else ('#d2bfa6','#7d6a70','#453b56','#1f1a34'))]; BZ,BZ2=PK('#ffcf7e','#6f8796'),PK('#a8743a','#46596a'); wb=lv(41,27)
    def fan_(x,y,s): # a gilded fan
        for a_ in np.linspace(-1.25,1.25,7): poly([(x,y),(x+math.sin(a_-.12)*s,y-math.cos(a_-.12)*s),(x+math.sin(a_+.12)*s,y-math.cos(a_+.12)*s)],GO)
        c.arc(x,y,s*.34,math.pi,0); c.close_path(); c.set_source_rgb(*GO); c.fill()
    def deco(l,rr,t,b,s,win=True):
        rect(l,t,rr-l,b-t,S2); rect(l,t,(rr-l)*.5,b-t,S1,.45); rect(rr-(rr-l)*.16,t,(rr-l)*.16,b-t,S3,.6); rect(l-.5,t-1,rr-l+1,1.5,S1); rect(l-.5,t+.5,rr-l+1,.4,S4,.5)
    for s,X in sides:
        region([(X(-20),-9),(X(X0),-9),(X(X0),lowT(X0)+1),(X(-20),140)])
        band(et,wb,S2,1,4); q=random.Random(9)
        for k in range(0,19):
            xm=X(8.5+k*17); t=et(xm)+6.4; b=wb(xm)-1.6; w=5.4; c.move_to(xm-w,b); c.line_to(xm-w,t+2.6); c.line_to(xm-w+1.6,t+2.6); c.line_to(xm-w+1.6,t+1.2); c.line_to(xm-w+3.4,t+1.2); c.line_to(xm-w+3.4,t); c.line_to(xm+w-3.4,t); c.line_to(xm+w-3.4,t+1.2); c.line_to(xm+w-1.6,t+1.2); c.line_to(xm+w-1.6,t+2.6); c.line_to(xm+w,t+2.6); c.line_to(xm+w,b); c.close_path()
            c.set_source(lg(0,t,0,b,(0,BZ2,1),(.5,BZ,1),(1,BZ2 if DAY else BZ,1))); c.fill(); [rect(xm-w+v*(2*w/5)-.22,t+(1.2 if v in(2,3) else 2.6),.45,b-t-2,S4) for v in range(1,5)]; [rect(xm-w,yy,2*w,.4,S4,.8) for yy in(t+6,t+12)]
            for _ in range(q.randint(2,3)): px=xm+q.uniform(-w+1.2,w-1.2); dot(px,b-3.6,.62,(.07,.06,.09),.9); rect(px-.8,b-3.1,1.6,3.1,(.07,.06,.09),.9)
            x=X(k*17); t=et(x); b=wb(x); rect(x-1.9,t-1.4,3.8,b-t+1.4,S1); rect(x+.7,t-1.4,1.2,b-t+1.4,S3,.75); [rect(x+d,t+1,.25,b-t-2,S4,.55) for d in(-.9,.1)]; fan_(xm,et(xm)+5.2,3.7)
        cv(lambda x:et(x)+5.7,.55,S4,.7); cv(lambda x:et(x)-.2,1.5,S1); cv(lambda x:et(x)+.9,.45,S4,.6)
        for k in range(0,6): x=X(k*68); t=et(x); deco(x-4.6,x+4.6,t-3.2,t+1,s); deco(x-3,x+3,t-5.6,t-3.2,s); deco(x-1.5,x+1.5,t-7.8,t-5.6,s); rect(x-.45,t-7,.9,8,GO)
        band(lambda x:wb(x)-1.8,upT,S2); cv(lambda x:wb(x)-1.8,.8,S1); cv(lambda x:wb(x)+.6,.7,GO)
        deck(ribT,upT,14,2.4,*((1.02,.76) if DAY else (1.05,.62)),3 if s>0 else 4); tunnels(ribT,upT,.14,.34,0,2.6); tunnels(ribT,upT,.58,.78,34,2.4); shade(upT,ribT,[(0,.22),(.3,.05),(1,0)])
        glass(clubT,lowT,9.4,11 if s>0 else 12,.7); band(ribT,clubT,PK('#0a0d1c','#2a2620')); curve(ribT,.6,GO,.95,-.3); c.restore()
        # end tower in three set-backs
        a,b=X0-18,X0+4; bt=lowT(X0)+1
        for ins,t,bb in((0,34,bt),(3,20,34),(6,9.6,20)):
            l,h_=sorted((X(a+ins),X(b-ins))); deco(l,h_,t,bb,s); n=int((h_-l)/3.1)
            for k in range(n): xx=l+(h_-l)*(k+.5)/n; rect(xx-.72,t+3,1.44,bb-t-4.4,BZ2); rect(xx-.72,t+3,.4,bb-t-4.4,S4,.5); [((not DAY) and r.random()<.55 and rect(xx-.72,yy-3.9,1.44,3.8,BZ), rect(xx-.8,yy,1.6,.45,S3)) for yy in np.arange(t+7,bb-1,4.4)]
        m=(X(a)+X(b))/2; fan_(m,9.4,5.6); rect(m-.4,1.6,.8,6,GO); (not DAY) and [rgl(m,yy,14,(1,.78,.42),.45) for yy in(14,40,66)]
    deck(wall,lowT,11,2.75,*((1.08,.78) if DAY else (1.18,.64)),5); tunnels(wall,lowT,.42,.68,0,3.0); region([(-20,0),(X0,0),(X0+12,140),(-20,140)]); shade(lowT,wall,[(0,.55),(.22,.24),(.6,.03),(1,0)]); c.restore(); region([(1108,0),(W-X0,0),(W-X0-12,140),(1108,140)]); shade(lowT,wall,[(0,.55),(.22,.24),(.6,.03),(1,0)]); c.restore()
    curve(lowT,2.4,S2,1,-.3); curve(lowT,.7,S1,1,-1.5); curve(lowT,.7,GO,.95,.6)
    for x in(34,170,W-170,W-34): bank(x,et(x)-9,6,2,pole=et(x))
elif KIND=='pyramids':
    lowT=lv(91,80); clubT=lv(84,71); ribT=lv(80,66); upT=lv(51,38); ct=lv(25,13); X0=286; r=random.Random(17); HZ=79; SUN=DAY
    if not DAY: c.rectangle(270,20,550,62); c.set_source(lg(0,20,0,80,(0,(.3,.35,.8),0),(1,(1,.60,.30),.42))); c.fill()
    c.rectangle(270,HZ-5,550,18); c.set_source(lg(0,HZ-5,0,92,(0,PKH('#4a3a5e','#f3d79c'),1),(.35,PKH('#4d3a50','#ecc47c'),1),(1,PKH('#6a4a44','#d9a557'),1))); c.fill()
    [line([(x,HZ-4.8+math.sin(x*.05)*.5),(x+30,HZ-4.8+math.sin(x*.05+1.5)*.5)],.8,PK('#5e4a6c','#fbe7b8'),.7) for x in range(270,820,30)]
    def pyr(x,by,hb,h,k,seed,cap=0,far=0):   # x of the tip, foot, half width, height, where the near edge falls, courses of blocks
        q=random.Random(seed); ty=by-h; A,B,D=(x-hb,by-1.6),(x+hb,by-1.4),(x+k*hb,by+2.2); fz=(.94,.85,.68) if DAY else (.24,.20,.42)
        L1,L2=[tuple(v+(f-v)*far for v,f in zip(rgb(z),fz)) for z in(('#f3cf8c','#b9824a') if DAY else ('#c98a4c','#4a3350'))]
        for P,co,sd in((A,L1,-1),(B,L2,1)):
            c.save(); c.move_to(x,ty); c.line_to(*P); c.line_to(*D); c.close_path(); c.set_source_rgb(*co); c.fill_preserve(); c.clip()
            if not DAY: c.rectangle(x-hb,ty,2*hb,h+4); c.set_source(lg(0,ty,0,by+2,(0,(.10,.08,.28),.88),(.45,(.30,.16,.28),.42),(.8,(1,.62,.24),.10 if sd<0 else .05),(1,(1,.80,.40),.62 if sd<0 else .30))); c.fill()
            n=int(h/1.05)
            for i in range(n):
                t=(i+.5)/n; w=lambda z:(x+(P[0]-x)*z,ty+(P[1]-ty)*z); m=lambda z:(x+(D[0]-x)*z,ty+(D[1]-ty)*z); a,b=w(t),m(t); smooth=t<cap+q.uniform(-.025,.03)
                line([a,b],.62,tuple(v*(.72 if DAY else .6) for v in co),.12 if smooth else .5); line([(a[0],a[1]+.42),(b[0],b[1]+.42)],.35,tuple(min(1,v*1.18) for v in co),.6)
                if not smooth:
                    for _ in range(int(4+t*30)): u=q.random(); px,py=a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u; rect(px,py,q.uniform(.6,2),.7,tuple(v*q.choice([.70,.8,1.12,1.2]) for v in co),q.uniform(.3,.7))
            if cap:   # the last of the smooth casing round the tip, broken off along a ragged edge
                z=cap; pts=[(x,ty)]; a=(x+(P[0]-x)*z,ty+(P[1]-ty)*z); b=(x+(D[0]-x)*z,ty+(D[1]-ty)*z); pts+= [(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u+q.uniform(-1.6,1.8)) for u in np.linspace(0,1,9)]; poly(pts,tuple(min(1,v*k_) for v,k_ in zip(co,(1.10,1.16,1.28) if DAY else (1.05,1.12,1.4))),.95 if DAY else .55); line(pts[1:],.8,tuple(v*.55 for v in co),.7)
            c.restore()
        line([(x,ty),D],.5,(1,.95,.78) if DAY else (.9,.65,.5),.55); line([(x,ty),A],.4,(1,.97,.85) if DAY else (.8,.6,.6),.6)
    pyr(434,80,34,27,.34,3,far=.24); [pyr(x,81,9,7.5,.3,k,far=.18) for k,x in((8,388),(9,404))]
    pyr(530,80.6,66,55.5,.32,1,cap=.27,far=.06); pyr(671,81,76,60,.30,2,far=0)
    if not DAY: [rgl(x,81,20,(1,.72,.32),.5) for x in(476,514,554,606,640,682,720)]
    def dune(y,amp,ph,cols,seed):
        f=lambda x:y-amp*(math.sin(x*.012+ph)+.45*math.sin(x*.031+ph*2.3)); c.move_to(270,95); [c.line_to(x,f(x)) for x in range(270,822,2)]; c.line_to(820,95); c.close_path(); c.set_source(lg(0,y-amp*1.4,0,y+9,(0,cols[0],1),(1,cols[1],1))); c.fill(); cv(f,.6,rgb(cols[2]),.9,270,820); q=random.Random(seed)
        for _ in range(90): x=q.uniform(274,800); d=q.uniform(1.4,8); w=q.uniform(6,22); line([(x,f(x)+d),(x+w/2,f(x+w/2)+d+.5),(x+w,f(x+w)+d)],.28,rgb(cols[3]),.45)
        return f
    f1=dune(82.4,1.3,.6,PKH(('#6d4d4a','#523a44','#c08a5c','#3b2a38'),('#f0cb84','#dca858','#fff0c4','#c48d43')),1)
    # camels walking the far crest
    def camel(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); co=PK('#1d1420','#7a4a24'); [line([(d,-3),(d+e_,0)],.62,co) for d,e_ in((-2.4,-.5),(-1.7,.5),(1.7,-.4),(2.4,.6))]
        c.move_to(-3.2,-2.6); c.curve_to(-3.6,-4.4,-2.4,-4.6,-1.4,-5); c.curve_to(-.6,-7,.6,-7,1.2,-5); c.curve_to(2.4,-4.8,2.8,-4.4,3.4,-4.2); c.curve_to(4.4,-4.2,4.4,-6.4,4.6,-7.4); c.line_to(6.6,-7); c.line_to(6.5,-6.3); c.line_to(5.5,-6.2); c.curve_to(5.4,-4,5,-2.6,3,-2.4); c.close_path(); c.set_source_rgb(*co); c.fill(); rect(-.9,-6.4,2,2.6,PK('#8a3a3a','#c8402f')); c.arc(.1,-8.2,.7,0,7); c.rectangle(-.6,-7.8,1.4,2); c.set_source_rgb(*PK('#c9b8c0','#fff6e2')); c.fill(); c.restore()
    for k in range(6): x=440+k*10.5; camel(x,f1(x)+.6,.74)
    # the Sphinx, resting on its plinth, looking across the sand
    def sphinx(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); L1,L2,L3,L4=[rgb(k) for k in (('#f2cc88','#cf9c56','#96652f','#5c3a1a') if DAY else ('#ffc27a','#b8764a','#5e3c44','#2a1a2c'))]
        rect(-22,-2,46,2.6,L2); rect(-22,-2,46,.6,L1); rect(-22,.1,46,.7,L3)
        c.move_to(-21,-2); c.curve_to(-24,-9,-17,-11.6,-11,-10.4); c.curve_to(-4,-9.6,2,-10.6,5,-10); c.curve_to(3.2,-13,4.4,-19,7,-21.4); c.curve_to(9.4,-22.8,13,-22.4,14.6,-19.8); c.line_to(15.4,-16.6); c.curve_to(14.8,-14,14,-13,13.6,-9.4); c.line_to(13.6,-4.6); c.line_to(23,-4.4); c.line_to(24.4,-2); c.set_line_width(1.5); c.set_source_rgba(*L4,.75); c.stroke()
        c.move_to(-21,-2); c.curve_to(-24,-9,-17,-11.6,-11,-10.4); c.curve_to(-4,-9.6,2,-10.6,6,-11.4); c.line_to(11,-10); c.line_to(12,-2); c.close_path(); c.set_source(lg(0,-11,0,-2,(0,L1,1),(.5,L2,1),(1,L3,1))); c.fill()
        c.move_to(-21,-2); c.curve_to(-21,-7.4,-14.6,-8,-12.4,-4.6); c.curve_to(-11.6,-3.2,-12,-2.4,-12.4,-2); c.close_path(); c.set_source_rgb(*L2); c.fill(); c.move_to(-20,-3.4); c.curve_to(-19,-7.4,-14.6,-7.6,-12.6,-4.6); c.set_line_width(.5); c.set_source_rgb(*L3); c.stroke()
        poly([(6,-4.6),(23,-4.4),(24.4,-3),(24.4,-2),(4,-2)],L1); line([(6,-4.6),(23,-4.4)],.4,(1,.97,.85)); line([(9,-3.1),(24,-2.9)],.35,L3); [line([(22.6+d,-3.8),(22.6+d,-2.1)],.25,L4) for d in(0,.8)]
        [line([(-10+k*3,-9.6),(-9.4+k*3,-3)],.3,L3,.5) for k in range(5)]; [line([(-20,-2-d),(10,-2.4-d)],.22,L3,.5) for d in(2,3.8,5.6,7.2)]
        c.move_to(5,-9.4); c.curve_to(3.2,-13,4.4,-19,7,-21.4); c.curve_to(9.4,-22.8,13,-22.4,14.4,-20.4); c.curve_to(15.2,-17,14.6,-14.4,14.2,-13); c.line_to(13.6,-9.4); c.close_path(); c.set_source(lg(4,0,15,0,(0,L3,1),(.5,L2,1),(1,L1,1))); c.fill()
        [line([(4.6+k*.25,-18.4+k*1.7),(9.2,-19+k*1.7)],.42,L3,.85) for k in range(6)]
        c.move_to(9.4,-20.2); c.curve_to(12,-21.2,14.2,-20.4,14.6,-18.8); c.line_to(15.2,-16.8); c.line_to(14.6,-16.2); c.curve_to(14.8,-14.6,14,-13,12.6,-12.6); c.curve_to(10.4,-12.8,9.2,-15,9.4,-20.2); c.close_path(); c.set_source_rgb(*L1); c.fill(); rect(12.2,-18.2,1.6,.6,L4); rect(12.8,-14.9,1.7,.4,L4,.8); line([(9.4,-20.2),(14.5,-19.6)],.5,L3); c.restore()
    if not DAY: rgl(609,83,30,(1,.7,.32),.6)
    sphinx(603,87,1.08)
    f2=dune(88.2,1.0,3.1,PKH(('#7d5648','#5a3e42','#d99a62','#402c38'),('#f5d28c','#e2ae5c','#fff4cf','#cc9548')),2)
    # date palms in small groves
    _F=[(330,90,25,-4,.60),(338,90.6,33,3,.70),(347,90.4,21,5,.52),(452,90,17,-3,.44),(459,90.4,23,3,.52),(562,90.4,18,3,.44),(569,90.4,13,-2,.38),(662,90.4,20,-3,.5),(669,90.8,27,4,.58),(741,90.4,31,-4,.68),(750,90.6,24,5,.58),(733,90,19,-3,.5)]
    for k,p in enumerate(_F): palm(*p,True,k)
    for k in range(60): x=r.uniform(292,796); y=89.4+r.uniform(0,1); [line([(x,y),(x+d,y-r.uniform(1,2.2))],.3,PK('#2a3a3c','#7f8f45')) for d in(-.8,0,.8)]
    # sandstone stands: a hall of painted columns under a flared cornice, and a sloping gate tower at the open end
    S1,S2,S3,S4=[rgb(k) for k in (('#fbe3b0','#e3bd7c','#b98b4e','#6f4b28') if DAY else ('#e8a968','#8a5a4c','#4e3444','#22162a'))]; RD,BU,GD,GN=[rgb(PKH(n,d)) for n,d in(('#8a3a3c','#c8472f'),('#2c5a8c','#2f86b8'),('#e0a03c','#f2b632'),('#2f6a5c','#3f9a78'))]
    def cavetto(f,h=5,x0=-9,x1=W+9):  # the flared Egyptian cornice with its painted leaves
        band(f,lambda x:f(x)+h,S2,1,4); [poly([(x,f(x)+.9),(x+2.1,f(x)+.9),(x+1.9,f(x)+h-1),(x+.35,f(x)+h-1)],(BU,RD,GN)[i%3],.75) for i,x in enumerate(np.arange(x0,x1,2.8))]; cv(lambda x:f(x)+.3,1.1,S1,1,x0,x1); cv(lambda x:f(x)+h-.2,1.0,S1,1,x0,x1); cv(lambda x:f(x)+h+.6,.7,S4,.6,x0,x1)
    GX=X0-13
    for s,X in sides:
        region([(X(-20),-5),(X(X0),-5),(X(X0),lowT(X0)+1),(X(-20),140)])
        band(lambda x:ct(x)+4,upT,PK('#3a2430','#7a5630'),1,4)
        for x in range(0,W,34):  # wall paintings and lamps between the columns
            y=mix(ct,upT,.62)(x+17); (not DAY) and rgl(x+17,y,15,(1,.62,.25),.9); rect(x+11,ct(x+17)+7,12,upT(x+17)-ct(x+17)-9,PK('#a8683e','#a97c46'),.55); [rect(x+12.4+k*3.2,y-3.4,1.2,4.6,(RD,BU,GN)[k],.8) or dot(x+13+k*3.2,y-4.3,.8,S1,.8) for k in range(3)]
        for q in range(0,20):
            x=X(q*17+3); t=ct(x)+5.4; b=upT(x)+.4; w=3.5; c.rectangle(x+w-.4,t+3,3,b-t-3); c.set_source_rgba(.08,.04,.05,.35); c.fill()
            c.rectangle(x-w,t+4,2*w,b-t-4); c.set_source(lg(x-w,0,x+w,0,(0,S2,1),(.3,S1,1),(.68,S2,1),(1,S3,1))); c.fill()
            for yy,h,co in((t+6.6,1.1,RD),(t+8,1.1,BU),(t+9.4,.7,GD),(b-4.6,1.1,GN)): rect(x-w,yy,2*w,h,co,.85); rect(x+w*.4,yy,w*.6,h,(0,0,0),.22)
            c.move_to(x-w+.3,t+5.6); c.curve_to(x-w+.2,t+3,x-w-1.8,t+2,x-w-2,t+1); c.line_to(x+w+2,t+1); c.curve_to(x+w+1.8,t+2,x+w-.2,t+3,x+w-.3,t+5.6); c.close_path(); c.set_source(lg(x-w-2,0,x+w+2,0,(0,S2,1),(.35,S1,1),(1,S3,1))); c.fill(); [line([(x+d*.55,t+5.4),(x+d,t+1.4)],.5,(GN,BU,GN,BU,GN)[k]) for k,d in enumerate((-4,-2,0,2,4))]; rect(x-3,t-.2,6,1.4,S2); rect(x-4.4,b-1.6,8.8,1.7,S2); rect(x-4.4,b-1.6,8.8,.4,S1)
        cavetto(ct)
        deck(ribT,upT,12,2.45,*((1.04,.78) if DAY else (1.05,.62)),3 if s>0 else 4); tunnels(ribT,upT,.2,.46,0,2.6); shade(upT,ribT,[(0,.42),(.3,.1),(1,0)])
        band(clubT,lowT,S2); band(ribT,clubT,PK('#120c14','#2b2018')); cv(lambda x:clubT(x)+.4,.9,S1); q=random.Random(6)
        for x in np.arange(0,W,4.2):   # carved signs along the front
            y0,y1=clubT(x+1)+1.6,lowT(x+1)-1.8; k=q.randrange(6); m=(y0+y1)/2; z=S4
            if k==0: c.arc(x+1.6,m,1.1,0,7); c.set_line_width(.5); c.set_source_rgb(*z); c.stroke(); dot(x+1.6,m,.35,z)
            elif k==1: line([(x+.4,y1),(x+.4,y0),(x+2.4,y0),(x+2.4,m)],.55,z)
            elif k==2: [line([(x+.2,y),(x+1,y-.6),(x+1.8,y),(x+2.6,y-.6)],.4,z) for y in(m-1,m+.6,m+2)]
            elif k==3: line([(x+1.4,y1),(x+1.4,m)],.6,z); c.arc(x+1.4,m-1,.95,0,7); c.set_line_width(.5); c.set_source_rgb(*z); c.stroke(); line([(x+.2,m+.8),(x+2.6,m+.8)],.5,z)
            elif k==4: poly([(x+.2,y1),(x+1.4,y0),(x+2.6,y1)],z,.8)
            else: rect(x+.4,y0+.4,.7,y1-y0-.6,z); rect(x+1.8,m,.7,y1-m,z)
        curve(ribT,.6,S1,.9,-.3); c.restore()
        # gate tower: sloping walls, corner rolls, cornice
        a,b=X0-31,X0+5; t=10; bt=lowT(X0)+2; P=[(X(a+5),t),(X(b-5),t),(X(b),bt),(X(a),bt)]; poly(P,S2); region(P); c.rectangle(min(X(a),X(b)),0,b-a,140); c.set_source(lg(min(X(a),X(b)),0,max(X(a),X(b)),0,(0,(1,1,.9),.25),(.5,(1,1,1),0),(1,(0,0,0),.28))); c.fill(); q=random.Random(4); y=t+6
        while y<bt: line([(X(a),y),(X(b),y)],.24,S4,.5); [line([(xx,y),(xx,y+4)],.22,S4,.45) for xx in np.arange(min(X(a),X(b))+(3 if int(y/4)%2 else 0),max(X(a),X(b)),6.4)]; y+=4
        if not DAY: c.rectangle(min(X(a),X(b)),t,b-a,bt-t); c.set_source(lg(0,t,0,bt,(0,(.05,.03,.15),.45),(.6,(0,0,0),0),(1,(1,.7,.3),.35))); c.fill()
        c.restore(); line([P[0],P[3]],1.3,S1 if s>0 else S3); line([P[1],P[2]],1.3,S3 if s>0 else S1); l_,h_=sorted((X(a+3),X(b-3))); poly([(l_-1,t-5),(h_+1,t-5),(h_-2,t),(l_+2,t)],S2); [poly([(x,t-4.2),(x+2,t-4.2),(x+1.7,t-.6),(x+.3,t-.6)],(BU,RD,GN)[i%3],.8) for i,x in enumerate(np.arange(l_+1.4,h_-2.6,2.7))]; rect(l_-1,t-5.6,h_-l_+2,1,S1); rect(l_+2,t-.4,h_-l_-4,.9,S1)
        # an obelisk with a gilded tip on the terrace beside it
        x=X(X0+27); poly([(x-2.4,lowT(x)),(x-1.6,31),(x+1.6,31),(x+2.4,lowT(x))],S2); poly([(x+.4,lowT(x)),(x+.3,31),(x+1.6,31),(x+2.4,lowT(x))],S3,.8); poly([(x-1.6,31),(x,25.6),(x+1.6,31)],GD); [rect(x-1,y,1.1,1.6,S4,.6) for y in np.arange(35,82,3.4)]; (not DAY) and rgl(x,84,14,(1,.7,.35),.6)
    deck(wall,lowT,11,2.75,*((1.08,.80) if DAY else (1.18,.66)),5); tunnels(wall,lowT,.42,.68,0,3.0)
    band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.6,S2); curve(lowT,.6,S1,1,-2.6); curve(lowT,.4,S4,.7,.7); [rect(x,lowT(x)-1.8,2.2,1.4,(RD,BU,GN,GD)[i%4],.8) for i,x in enumerate(np.arange(0,W,4.6))]
    for x in range(X0+44,W-X0-40,34): y=lowT(x)-2.4; rect(x-1.4,y-2.4,2.8,2.4,S2); poly([(x-2,y-4),(x+2,y-4),(x+1,y-2.2),(x-1,y-2.2)],GD); flame(x,y-3.8,1.7)
    for x in(70,172,W-172,W-70): bank(x,ct(x)-7,6,2,pole=ct(x))
elif KIND=='future':
    lowT=lv(92,81); r=random.Random(23); HZ=88; WH,WD,NV,CY=PK('#c9d8f6','#ffffff'),PK('#4a5f9a','#b3c3d6'),PK('#0c1436','#5b6f8c'),PK('#7fe6ff','#8fd6f2')
    if not DAY: c.rectangle(-10,0,W+20,92); c.set_source(lg(0,14,0,90,(0,(.4,.3,.9),0),(.7,(.75,.35,.85),.38),(1,(1,.55,.62),.6))); c.fill()
    fz=(.72,.86,.96) if DAY else (.42,.28,.58)
    def spire(x,w,h,lay,kind):   # smooth glass towers: sails, twists, needles and rings
        hz=(.66,.36,0)[lay]; m=lambda n,d:tuple(v+(f-v)*hz for v,f in zip(PK(n,d),fz)); L_,M_,D_=m('#4a63b8','#f4fbff'),m('#22357e','#6cacd2'),m('#0e1a48','#2b6a96'); t=HZ-h
        if kind=='sail': pts=lambda:(c.move_to(x-w/2,HZ+3),c.curve_to(x-w/2,HZ-h*.55,x-w*.2,t+h*.12,x+w*.36,t),c.curve_to(x+w*.62,HZ-h*.6,x+w*.52,HZ-h*.3,x+w/2,HZ+3),c.close_path())
        elif kind=='needle': pts=lambda:(c.move_to(x-w/2,HZ+3),c.curve_to(x-w*.44,HZ-h*.4,x-w*.12,HZ-h*.7,x,t),c.curve_to(x+w*.12,HZ-h*.7,x+w*.44,HZ-h*.4,x+w/2,HZ+3),c.close_path())
        else: pts=lambda:(c.move_to(x-w*.42,HZ+3),c.curve_to(x-w*.62,HZ-h*.4,x-w*.34,HZ-h*.7,x-w*.4,t+w*.3),c.curve_to(x-w*.2,t-w*.1,x+w*.2,t-w*.1,x+w*.4,t+w*.3),c.curve_to(x+w*.34,HZ-h*.7,x+w*.62,HZ-h*.4,x+w*.42,HZ+3),c.close_path())
        c.save(); pts(); c.set_source(lg(x-w*.5,0,x+w*.5,0,(0,M_,1),(.24,L_,1),(.5,M_,1),(1,D_,1))); c.fill_preserve(); c.clip()
        y=t+2
        while y<HZ: rect(x-w,y,2*w,.45,(1,1,1),(.55 if DAY else .16)*(1-hz)); (not DAY) and [r.random()<.42 and rect(xx,y+.7,1.5,.9,r.choice([(1,.86,.6),(.65,.92,1),(1,.72,.86)]),r.uniform(.5,1)*(1-hz*.7)) for xx in np.arange(x-w/2,x+w/2,2.1)]; y+=2.3
        c.restore()
        if lay==2 or (lay and kind=='needle'): 
            if kind=='needle': line([(x,t+1),(x,t-7)],.5,L_); (not DAY) and rgl(x,t-7,4,(.6,.95,1),.9)
            if kind=='ring': yy=t+h*.24; [ (c.save(),c.translate(x,yy+d),c.scale(w*.95,1.9),c.arc(0,0,1,0,7),c.restore(),c.set_line_width(q_),c.set_source_rgb(*co),c.stroke()) for d,q_,co in((.5,1.5,D_),(0,1.1,L_ if DAY else CY)) ]; (not DAY) and rgl(x,yy,w*1.6,(.4,.85,1),.3)
    for lay,L0 in enumerate(([(292+k*15.5+r.uniform(-3,3),r.uniform(8,13),r.uniform(22,50),r.choice(['sail','needle','ring'])) for k in range(33)],[(300+k*27+r.uniform(-5,5),r.uniform(11,16),r.uniform(24,42),r.choice(['sail','needle','sail','ring'])) for k in range(19)],[(396,17,42,'sail'),(424,13,30,'sail'),(452,16,47,'needle'),(486,19,41,'ring'),(516,13,30,'sail'),(544,20,54,'needle'),(574,14,33,'sail'),(603,19,46,'sail'),(634,15,36,'ring'),(662,16,48,'needle'),(694,17,38,'sail'),(726,13,33,'sail'),(360,14,36,'needle')])):
        for a in L0: spire(*a[:3],lay,a[3])
        if lay<2: c.rectangle(-10,8,W+20,86); c.set_source(lg(0,8,0,92,(0,fz,0),(1,fz,(.36,.24)[lay]))); c.fill()
    for a,b,y in((452,486,66),(603,634,68)): c.move_to(a+3,y); c.curve_to(a+12,y-3,b-12,y-3,b-3,y); c.set_line_width(1.5); c.set_source_rgb(*WH); c.stroke(); c.move_to(a+3,y+.9); c.curve_to(a+12,y-2.1,b-12,y-2.1,b-3,y+.9); c.set_line_width(.5); c.set_source_rgb(*PK('#7fe6ff','#6d9cc0')); c.stroke()
    # a few small craft with soft trails
    def craft(x,y,s,m):
        c.save(); c.translate(x,y); c.scale(s*m,s); c.rectangle(-26,-.5,23,1); c.set_source(lg(-26,0,-3,0,(0,(.6,.9,1),0),(1,(.75,.95,1),.85 if not DAY else .7))); c.fill(); c.move_to(-4.6,.4); c.curve_to(-3,-2.2,1.6,-2.4,5.4,.1); c.curve_to(3,1.7,-2.4,1.7,-4.6,.4); c.set_source_rgb(*PK('#dfe8ff','#ffffff')); c.fill(); c.move_to(-4.6,.5); c.curve_to(-1,1,3,.9,5.4,.1); c.curve_to(3,1.7,-2.4,1.7,-4.6,.4); c.set_source_rgb(*PK('#3c4f90','#7f98b6')); c.fill(); c.move_to(.4,-1.6); c.curve_to(2,-1.6,3,-1,3.8,-.4); c.line_to(.6,-.5); c.close_path(); c.set_source_rgb(*PK('#ffd98a','#3f6f96')); c.fill(); c.restore()
    for a in((470,36,.8,1),(640,33,.9,-1),(572,45,.55,1),(415,45,.5,-1)): craft(*a)
    c.rectangle(-10,84,W+20,10); c.set_source(lg(0,84,0,93,(0,fz,0),(1,fz,.75))); c.fill()
    # floating decks: long blades of seats in a white shell, wide at the outside and drawn to a point, with light and air beneath each one
    U2=lambda x:(max(0,1-x/372))**1.25
    def blade(X,s,tipx,tipy,t0,b0,rows,seed,hull):   # t0/b0: top and bottom of the seats at the outside edge
        g=lambda x:max(0,1-x/tipx); tp=lambda x:tipy-(tipy-t0)*g(x)**.86; bt=lambda x:tipy+.4-(tipy-b0)*g(x)**1.02; hl=lambda x:bt(x)+hull*g(x)**.6+1.0
        xs=np.linspace(-12,tipx,70); T=[(X(x),tp(x)) for x in xs]; B=[(X(x),bt(x)) for x in xs]; Hh=[(X(x),hl(x)) for x in xs]
        if not DAY: [rgl(X(x),hl(x)+3,24*(.35+g(x)),(.35,.85,1),.34) for x in range(0,int(tipx*.86),22)]
        poly(B+Hh[::-1],WD); q=[(X(x),(bt(x)+hl(x))/2) for x in xs]; poly(B+q[::-1],WH); line(Hh,.9,PK('#7fe6ff','#ffffff')); line([(a,b-.9) for a,b in Hh],.35,PK('#20347a','#7f98b6'),.8); line(q,.4,PK('#7f98d8','#8fa6c0'),.8)
        for x in np.arange(6,tipx*.9,13): line([(X(x),bt(x)+.8),(X(x-4),(bt(x)+hl(x))/2)],.3,PK('#7f98d8','#9fb3ca'),.8); rect(X(x)-1.8,hl(x)-(hl(x)-bt(x))*.30,3.6,.7,(1,.95,.8) if not DAY else (.35,.55,.72),.9)
        region(T+B[::-1]); xx=lambda x:x if s>0 else W-x; ft,fb=(lambda x:tp(xx(x)) if xx(x)<tipx else tipy),(lambda x:bt(xx(x)) if xx(x)<tipx else tipy); deck(fb,ft,rows,2.35,*((1.04,.82) if DAY else (1.12,.72)),seed); shade(ft,fb,[(0,.30),(.35,.06),(1,0)]); c.restore()
        line(T,1.9,WH); line([(a,b+.8) for a,b in T],.4,PK('#20347a','#8fa6c0'),.8); line(B,.8,PK('#a9f0ff','#ffffff')); line([(X(x),bt(x)-1.9) for x in xs[:-8]],.3,CY,.8)
    for s,X in sides:
        # tall ribs that rise from behind the decks and sweep over towards the middle
        for k,(x0,x1,y1) in enumerate(((-6,250,-8),(66,318,-8),(138,372,-8),(212,408,2))):
            P=lambda t:((1-t)**3*X(x0)+3*(1-t)**2*t*X(x0-26)+3*(1-t)*t*t*X(x0+40)+t**3*X(x1),(1-t)**3*92+3*(1-t)**2*t*48+3*(1-t)*t*t*(6+k*2)+t**3*y1); L=[P(t) for t in np.linspace(0,1,50)]; wd=lambda t:4.6*(1-t)**.8+.8
            a=[(p[0]-wd(i/49)*.5,p[1]) for i,p in enumerate(L)]; b=[(p[0]+wd(i/49)*.5,p[1]+wd(i/49)*.45) for i,p in enumerate(L)]; poly(a+b[::-1],WD); line(a,1.0,WH); line([(p[0]+.4,p[1]+.5) for p in L],.5,PK('#7fe6ff','#e8f8ff'),.95)
            if k<3: # glass web between ribs
                P2=lambda t,j=k+1:(lambda z:((1-t)**3*X(z[0])+3*(1-t)**2*t*X(z[0]-26)+3*(1-t)*t*t*X(z[0]+40)+t**3*X(z[1]),(1-t)**3*92+3*(1-t)**2*t*48+3*(1-t)*t*t*(6+j*2)+t**3*z[2]))(((-6,250,-8),(66,318,-8),(138,372,-8),(212,408,2))[j]); q=[P2(t) for t in np.linspace(0,1,50)]; poly(L+q[::-1],(.72,.90,1) if DAY else (.25,.38,.85),.34 if DAY else .28); [line([L[i],q[i]],.35,WH,.55) for i in range(8,48,4)]
        blade(X,s,408,72,6,40,13,3 if s>0 else 4,8); blade(X,s,338,86,51,72,9,7 if s>0 else 8,5.5)
        # the dark gap under the lower blade, then a lit concourse
    region([(-20,60),(1108,60),(1108,140),(-20,140)])
    for s,X in sides: poly([(X(-10),lowT(0)-5.4),(X(150),lowT(150)-4.6),(X(352),lowT(352)-1.6),(X(352),lowT(352)+1),(X(-10),lowT(0)+2)],NV); [rect(min(X(x),X(x+8)),lowT(x+4)-3.8*(1-x/420),8,2.6*(1-x/420),PK(r.choice(['#7fe0ff','#ffe2a8','#c9b4ff']),r.choice(['#bfe2f5','#dcf0fa','#9cc8e2'])),.9) for x in range(-4,330,10)]
    c.restore()
    deck(wall,lowT,11,2.75,*((1.10,.84) if DAY else (1.22,.72)),5); tunnels(wall,lowT,.42,.68,0,3.0); curve(lowT,2.4,WH,1,-.6); curve(lowT,.7,PK('#7fe6ff','#8fb6d6'),1,.8)
    for x in range(330,760,8): line([(x,lowT(x)-1),(x,lowT(x)-3.8)],.25,(.85,.95,1),.7)
    pass
elif KIND=='dome':
    lowT=lv(91,80); clubT=lv(84,71.5); ribT=lv(80,66.5); upT=lv(61,47); r=random.Random(12); VX,VY=544,86
    # arched beams march towards the viewer from a tall glass wall at the far end; each is the same arch seen closer
    AR=lambda u:63*(1-abs(u)**2.6)**.5 if abs(u)<1 else 0            # height of the far arch above the vanishing line
    ARX=352; PT=lambda u,s:(VX+u*ARX*s,VY-AR(u)*s-0); US=np.sin(np.linspace(-math.pi/2,math.pi/2,121)); SS=[1,1.16,1.38,1.70,2.2,3.0]
    W1,W2,W3=PK('#fff0d2','#ffffff'),PK('#8c95b8','#c3cfdd'),PK('#39456e','#7f90a8')
    # what is outside: far hills, a low town and trees, with the sky above left clear
    q=random.Random(3)
    for col,yb,am in((PK('#1a2856','#b4cfe0'),44,4),(PK('#121d42','#9cc0cc'),49,3)): c.move_to(150,70); [c.line_to(x,yb-am*(math.sin(x*.017+yb)+.5*math.sin(x*.041+yb*2))) for x in range(150,942,4)]; c.line_to(940,70); c.close_path(); c.set_source_rgba(*col,.95); c.fill()
    x=190
    while x<900:
        w=q.uniform(8,17); h=q.uniform(6,19)*(1.15-.5*(abs(x-544)/370)**2); rect(x,57-h,w,h+4,PK(q.choice(['#1a2a5e','#22356f','#16244f']),q.choice(['#8fb6d2','#a9c8dc','#7ba4c4','#d3c6b0'])),1); rect(x+w*.7,57-h,w*.3,h+4,(0,0,.1),.16); rect(x,57-h,w*.7,.5,(1,1,1),.6 if DAY else .2); [q.random()<(.5 if not DAY else .8) and rect(x+1.4+a*2.3,59-h+b*2.8,1.1,1.4,PK('#ffd98a','#f2fafe'),.95 if not DAY else .7) for a in range(int((w-2)/2.3)) for b in range(int(h/2.8))]; x+=w+q.uniform(0,5)
    for x in np.arange(180,910,4.4): dot(x+q.uniform(-1,1),54.6+q.uniform(-.8,.8),q.uniform(1.8,3.2),PK(q.choice(['#0f2a2c','#143636']),q.choice(['#4f8a58','#5f9c62','#437c4e'])))
    # glass wall: tall panes, two transoms, slanting reflections
    FA=[PT(u,1) for u in US]; region(FA+[(VX+ARX,90),(VX-ARX,90)]); rect(150,0,790,90,(.72,.88,1) if DAY else (.16,.24,.52),.10 if DAY else .10)
    for x in range(544-17*24,544+17*24+1,17): line([(x+.7,10),(x+.7,70)],.6,W3,.7); line([(x,10),(x,70)],.9 if (x-544)%68 else 1.7,W1 if DAY else PK('#a9b4d8','#ffffff'))
    for y in(36,48): cv(lambda x:y+3*((x-544)/352)**2*0+0,.7,W1 if DAY else PK('#a9b4d8','#ffffff'),.9,150,940)
    for x in range(170,930,68): poly([(x+26,20),(x+40,20),(x+18,66),(x+4,66)],(1,1,1),.15 if DAY else .05)
    c.restore()
    # clear roof between the beams: panels bright towards the ridge, with fine glazing bars running to the far end
    for a,b in zip(SS,SS[1:]):
        for i in range(0,120,5):
            u0,u1=US[i],US[i+5]; p=[PT(u0,a),PT(u1,a),PT(u1,b),PT(u0,b)]; v=.5+.5*math.sin(i*.33+a*7); poly(p,(.90,.965,1) if DAY else (.10+.08*v,.16+.10*v,.40+.08*v),.16+.14*v if DAY else .34)
            m=lambda t,z:tuple((p[0][k]*(1-t)+p[1][k]*t)*(1-z)+(p[3][k]*(1-t)+p[2][k]*t)*z for k in(0,1)); poly([m(.15,.06),m(.42,.06),m(.22,.94),m(.05,.94)],(1,1,1),.26 if DAY else .10)
    for i in range(0,121,5): P_=[PT(US[i],s) for s in(1,3)]; line([(P_[0][0]+.5,P_[0][1]+.6),(P_[1][0]+.8,P_[1][1]+1)],.9,W3,.7); line(P_,.75 if i%10 else 1.3,W1 if DAY else PK('#c9cfe6','#ffffff'),.95)
    # the beams, far to near: white curved steel with a shaded inner face and a line of lamps set into it
    for n,s in list(enumerate(SS))[:5]:
        w=1.5+1.7*(s-1)*1.9+(.9 if n==0 else 0); L=[PT(u,s) for u in US]; dn=[(x+(VX-x)*.0035*w,y+w) for x,y in L]; dn2=[(x+(VX-x)*.006*w,y+w*1.7) for x,y in L]
        poly(dn+dn2[::-1],W3); poly(L+dn[::-1],W2); line(L,.55+.25*s,W1); line([(x,y-.2) for x,y in dn],.3,W1,.7)
        lm=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(dn,dn2)]; step=3 if n else 4
        for i in range(2,119,step): x,y=lm[i]; (-10<x<W+10 and y<72) and ((not DAY) and rgl(x,y,5+4*s,(1,.86,.60),.40), dot(x,y,.42+.28*s,(1,.97,.86)))
    if not DAY: c.rectangle(0,0,W,72); c.set_source(lg(0,0,0,72,(0,(1,.80,.52),.0),(1,(1,.76,.46),.10))); c.fill()
    # upper deck tucked under the roof, with a warm concourse behind the last row
    band(lambda x:upT(x)-5.2,upT,PK('#5a3f2a','#6f7f94')); [rect(x+.8,upT(x+5)-4.2,9,3,PK(r.choice(['#ffdc96','#ffcf80','#e0a860']),r.choice(['#dcecf6','#b9d2e4','#ffe9c0'])),.95) for x in range(0,W,11)]; cv(lambda x:upT(x)-5.4,1.7,W1); cv(lambda x:upT(x)-4.4,.5,W3)
    deck(ribT,upT,9,2.35,*((1.04,.80) if DAY else (1.18,.86)),3); tunnels(ribT,upT,.2,.52,0,2.6); shade(upT,ribT,[(0,.34),(.3,.08),(1,0)])
    band(ribT,clubT,PK('#0a0d1c','#1b2536')); curve(ribT,.7,W1,.95,-.3); [line([(x,ribT(x)),(x,ribT(x)-2)],.2,(.9,.93,1),.6) for x in range(0,W,5)]
    glass(clubT,lowT,8.5,21,.92); curve(clubT,.9,W1,1,.2)
    deck(wall,lowT,11,2.75,*((1.08,.82) if DAY else (1.28,.86)),5); tunnels(wall,lowT,.42,.68,0,3.0); shade(lowT,wall,[(0,.4),(.2,.12),(.6,.0),(1,0)]); curve(lowT,2.2,W1,1,-.6); curve(lowT,.6,PK('#c99a58','#9fb3ca'),1,.8)
    if not DAY: band(upT,wall,(1,.72,.40),.10)
field_side()
if KIND=='newyork': [poly([(x+.8,wall(x)+6.4),(x+4.2,wall(x)+2.4),(x+7.6,wall(x)+6.4),(x+6.4,wall(x)+6.4),(x+4.2,wall(x)+3.8),(x+2,wall(x)+6.4)],PK('#a87f42','#c9a552'),.75) for x in np.arange(0,W,8.5)]
if KIND=='chicago': [rect(x+.8,wall(x)+2.4,15.4,.4,PK('#8f8aa0','#efe4cc'),.6) for x in range(0,W,17)]
if KIND=='pyramids':
    for i,x in enumerate(np.arange(0,W,8.5)): rect(x+.8,wall(x)+2.2,6.9,1.2,(RD,BU,GD,GN)[i%4],.75); poly([(x+1.4,wall(x)+8.6),(x+4.2,wall(x)+4.4),(x+7,wall(x)+8.6)],S1,.35)
if KIND=='future': curve(wall,1.1,CY,1,1.4); [rect(x,wall(x)+3.4,11,.6,WH,.5) for x in range(0,W,17)]
sys.argv=[sys.argv[0],sys.argv[1]+'/'+KIND+'-',sys.argv[2]]; exec(src[j:].replace("{sys.argv[1]}/{n}","{sys.argv[1]}{n}"))
