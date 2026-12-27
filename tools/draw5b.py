# the other six: Lunar Bowl, Yosemite, Dubai, Swiss Alps, Las Vegas and London. Run by draw5.py.
def usflag(x,y,w): R_,B_,W_=P2('#a8303c','#c23a42'),P2('#2c448c','#2f4f9c'),P2('#d8dcec','#ffffff'); [rect(x,y+k*w*.095,w,w*.098,R_ if k%2==0 else W_) for k in range(7)]; rect(x,y,w*.44,w*.38,B_)
def bird_none(): pass
if KIND=='lunar':
    g=C.LinearGradient(0,0,0,90); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in((0,'#03050f','#05070f'),(.6,'#070d22','#0a0e1c'),(1,'#0e1a3e','#141a2c'))]; c.rectangle(-5,-5,W+10,110); fill(g)
    for k in range(620): x,y=r.uniform(0,W),r.uniform(0,78); s_=r.random()**5*.62+.16; dot(x,y,s_,r.choice([(1,1,1),(.82,.90,1),(1,.93,.80)]),r.uniform(.35,.95))
    for k in range(900): u=r.random(); x=u*W; y=46-34*u+r.gauss(0,5.6); dot(x,y,r.uniform(.12,.3),(.80,.86,1),r.uniform(.12,.5))   # the Milky Way
    for x,y in((342,20),(470,12),(690,34),(724,11)): dot(x,y,.8,WHT); line([(x-2.6,y),(x+2.6,y)],.18,WHT,.7); line([(x,y-2.6),(x,y+2.6)],.18,WHT,.7)
    # Earth, hanging over the horizon
    def earth(x,y,R):
        rgl(x,y,R*2.2,(.30,.58,1),.40 if DAY else .62); c.arc(x,y,R*1.045,0,7); c.set_source_rgba(.55,.80,1,.55); c.fill(); c.save(); c.arc(x,y,R,0,7); c.clip(); c.rectangle(x-R,y-R,2*R,2*R); fill(lg(x-R,y-R,x+R,y+R,(0,'#3f9ae6',1),(.5,'#1f6cc8',1),(1,'#123f8c',1)))
        c.translate(x,y); c.rotate(-.30); c.scale(R/10,R/10); LN,LD,SA=rgb('#4f9a4e'),rgb('#2f7040'),rgb('#c8b072')
        path((-6.6,-5.8),(-4.6,-7.8,-1.4,-8.6,.6,-8),(1.8,-7,.2,-6.2,-.2,-5.2),(.9,-4.8,1.6,-4.2,1.2,-3.6),(.2,-3.2,-.8,-2.6,-1,-1.6),(-.9,-.6,-1.6,-.9,-2,-1.4),(-3,-1.4,-2.8,-.2,-1.8,.2),(-1,.4,-.8,1,-.2,1.3),(-1.4,1.4,-3,.4,-3.6,-.8),(-4.6,-2.4,-6,-4,-6.6,-5.8)); fill(LN)
        path((-3.8,-3.8),(-2.8,-4,-2.2,-2.8,-2.4,-1.8),(-3.4,-1.6,-4,-2.6,-3.8,-3.8)); fill(SA,.8)
        path((-.4,1.2),(1,.6,2.8,1.4,3.6,2.4),(4.8,3,5,3.8,4.2,5),(3.6,6.2,2.8,6.6,2.4,7.8),(1.9,9,1.4,9.4,1.1,9.2),(.8,7.6,1,6,.4,4.8),(-.6,3.6,-1.2,2.2,-.4,1.2)); fill(LN); path((.4,1.8),(1.8,1.6,2.8,2.4,2.8,3.4),(1.8,4.2,.6,3.4,.4,1.8)); fill(LD)
        path((7.4,-5),(8.6,-4.6,10,-3,10,-1),(9,.6,8.2,-.4,7.4,-1.4),(6.6,-2.6,6.6,-4,7.4,-5)); fill(SA); path((1.6,-9),(3,-9.6,4.4,-9,4,-7.8),(3,-6.8,2,-7.6,1.6,-9)); fill(WHT); path((-6,9),(-2,8.2,3,8.6,6,9),(4,11,-4,11,-6,9)); fill(WHT)
        q=random.Random(4)
        for px,py,l_,b_ in((-5,-4,6,-.5),(2,-2.6,6.4,.7),(-7.6,1,5.6,.6),(3,.2,5.6,-.6),(-4.6,4.6,5,.7),(4.6,5.6,4,-.5),(-1,-6.4,5,.4),(1.4,3,3.2,.5),(-8,-1.6,3.6,-.3)):
            for u in range(5): ox,oy=q.gauss(0,.35),q.gauss(0,.35); c.move_to(px+ox,py+oy); c.curve_to(px+l_*.3+ox,py-b_*2+oy,px+l_*.6+ox,py+b_*2+oy,px+l_*q.uniform(.7,1.05),py+oy); c.set_line_width(q.uniform(.12,.40)); c.set_line_cap(1); c.set_source_rgba(1,1,1,q.uniform(.35,.8)); c.stroke()
        c.set_line_cap(0); c.restore(); c.save(); c.arc(x,y,R,0,7); c.clip(); g=C.RadialGradient(x-R*.55,y-R*.35,R*.25,x-R*.45,y-R*.25,R*1.75); g.add_color_stop_rgba(0,1,1,1,.16); g.add_color_stop_rgba(.45,0,.04,.16,0); g.add_color_stop_rgba(.78,0,.02,.10,.72); g.add_color_stop_rgba(1,0,.01,.06,.93); c.set_source(g); c.paint(); c.restore()
    earth(561,25.5,18.5)
    land(KIND)
    LW,LG_,LK,OR,GF,GF2=P2('#c9d6f2','#ffffff'),P2('#6f86b8','#c2c6cd'),P2('#22305a','#5a606c'),P2('#e8843a','#e8702a'),P2('#e0b45a','#f2c14e'),P2('#8a6430','#b07f28'); WN=(1,.86,.55) if not DAY else rgb('#3d6f9c')
    def lander(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); oval(2,.4,15,1.5,(0,0,0),.45)
        for d in(-1,1): line([(d*4,-8),(d*11,-.4)],.8,GF2); line([(d*6,-4.4),(d*11,-.4)],.5,GF2); line([(d*4,-3.4),(d*11,-.4)],.4,GF2); oval(d*11,-.1,1.9,.5,GF)
        poly([(-6.4,-3.4),(-5,-2.2),(5,-2.2),(6.4,-3.4),(6.4,-7.6),(5,-8.8),(-5,-8.8),(-6.4,-7.6)],GF); poly([(1.8,-2.2),(5,-2.2),(6.4,-3.4),(6.4,-7.6),(5,-8.8),(1.8,-8.8)],GF2,.8); q=random.Random(3); [poly([(px,py),(px+q.uniform(-1.4,1.4),py+q.uniform(.4,1.6)),(px+q.uniform(.4,1.8),py+q.uniform(-.4,.8))],WHT,q.uniform(.12,.4)) for px,py in [(q.uniform(-5.6,4.4),q.uniform(-8.4,-3.6)) for _ in range(26)]]; path((-1.8,-2.2),(-1.2,-3,1.2,-3,1.8,-2.2),(2.8,-.8),(-2.8,-.8)); fill(LK)
        poly([(-4.4,-8.8),(-5,-12),(-3.6,-15.6),(-.6,-17),(2.6,-16.4),(4.6,-13.4),(4.4,-8.8)],LG_); poly([(-4.4,-8.8),(-5,-12),(-3.6,-15.6),(-.6,-17),(-.2,-12),(-.6,-8.8)],LW); poly([(-3.8,-13.6),(-2,-14.4),(-2.2,-12.2)],WN if not DAY else rgb('#1d2a3c')); poly([(1,-14.2),(2.8,-13.4),(1.2,-12)],WN if not DAY else rgb('#1d2a3c')); rect(-1.6,-11.6,2.4,2.8,LK); [line([(-1.5-k*.12,-2.4+k*.2),(1.1-k*.12,-2.4+k*.2)],.01,LK) for k in range(1)]; line([(-1,-8.8),(-3.4,-.4)],.3,LG_); line([(.6,-8.8),(-1.8,-.4)],.3,LG_); [line([(-1.2-k*.28,-8+k*.9),(.4-k*.28,-8+k*.9)],.25,LG_) for k in range(9)]
        line([(2,-16.4),(3.4,-20)],.35,LG_); c.arc(3.8,-20.6,1.7,2.4,5.6); c.close_path(); fill(LW); line([(-2.6,-16),(-3,-19)],.3,LG_); dot(-3,-19.2,.5,OR); c.restore()
    lander(446,88.6,1.24)
    def astro(x,y,s,arm=0):
        c.save(); c.translate(x,y); c.scale(s,s); oval(1.6,.1,3,.4,(0,0,0),.4); rect(-1.35,-3.4,1.15,3.4,LG_); rect(.25,-3.4,1.15,3.4,LW); rect(-1.9,-7,3.8,3.9,LW); rect(-2.7,-7.2,1.2,3.4,LG_); line([(1.6,-6.4),(3.4,-4.6 if not arm else -8.4)],1.05,LW); line([(-1.4,-6.4),(-2.8,-4.2)],1.0,LG_); dot(.1,-8.5,1.75,LW); path((-.6,-9.3),(.6,-9.9,1.8,-9.4,1.8,-8.4),(1.6,-7.6,.4,-7.5,-.4,-8)); fill(GF); rect(-.8,-5.8,1.6,1,OR); c.restore()
    line([(486,88.4),(486,73.6)],.45,LG_); usflag(486.2,73.8,9.4); astro(480,88.8,1.0,1); astro(508,87,.82)
    def rover(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); oval(1,.3,9,.9,(0,0,0),.4); [c.arc(d,-1.7,1.7,0,7) or fill(LK) or c.arc(d,-1.7,.9,0,7) or fill(LG_) for d in(-5.4,5.4)]; rect(-7,-4,14,1.2,GF); rect(-3,-6.8,2.4,2.8,LW); rect(.6,-6.8,2.4,2.8,LW); line([(6,-4),(6,-9)],.3,LG_); c.arc(6,-10,2,.4,3.6); c.close_path(); fill(GF); line([(-6,-4),(-6.6,-8)],.3,LG_); c.restore()
    rover(536,88.8,.9)
    # a small settlement under the ridge: domes, a greenhouse, tanks, sun panels and a big dish
    def hab(x,y,R,gr=0):
        (not DAY) and rgl(x,y-R*.4,R*2.4,(1,.82,.5) if not gr else (.5,1,.7),.42); path((x-R,y),(x-R,y-R*1.12,x+R,y-R*1.12,x+R,y)); fill(lg(x-R,0,x+R,0,(0,LW,1),(.6,LG_,1),(1,LK,1)))
        if gr: path((x-R*.86,y-.6),(x-R*.86,y-R*.98,x+R*.86,y-R*.98,x+R*.86,y-.6)); fill(P2('#8cf0b8','#9fd8c0'),.92); q=random.Random(int(x)); [dot(x+q.uniform(-.7,.7)*R,y-q.uniform(.08,.34)*R,R*q.uniform(.08,.16),P2(q.choice(['#2f9a5c','#1f7a48']),q.choice(['#3f8a4a','#2f6f3c']))) for _ in range(22)]
        for u in(-.6,-.2,.2,.6): c.move_to(x+u*R*1.0,y); c.curve_to(x+u*R*1.0,y-R*.6,x+u*R*.6,y-R*.8,x+u*R*.2,y-R*.84); c.set_line_width(.3); c.set_source_rgba(*LK,.5); c.stroke()
        if not gr: [oval(x+u*R,y-R*.34,R*.10,R*.10,WN) for u in(-.6,-.3,0,.3,.6)]; rect(x-R*1.0,y-R*.62,0,0,WHT)
        rect(x-R*1.04,y-1,R*2.08,1.2,LG_); rect(x-R*1.04,y-1,R*2.08,.35,LW)
    line([(652,84.4),(740,84.4)],2.2,LG_); line([(652,83.8),(740,83.8)],.6,LW); hab(660,86,8.6); hab(690,86.4,12.4,1); hab(722,86,9.4); hab(746,86.4,6.4)
    for d in(-3.4,3.4): line([(772+d,87),(772,70)],.6,LG_)
    c.save(); c.translate(772,66.5); c.rotate(-.62); path((-10,0),(-7,6.6,7,6.6,10,0)); fill(lg(-10,0,10,0,(0,LW,1),(1,LG_,1))); oval(0,0,10,2.1,LK); oval(0,.3,9,1.6,LG_); line([(-5,0),(0,-7),(5,0)],.35,LW); dot(0,-7,.9,OR); c.restore()
    for k in range(4): x=618-k*13+0; 
    for x in(600,614): line([(x,88.6),(x,83.6)],.6,LG_); poly([(x-6,84.8),(x+3.6,80),(x+6,82.2),(x-3.6,87)],P2('#1d3c86','#27427a')); [line([(x-6+k*2.4,84.8-k*1.2),(x-3.6+k*2.4,87-k*1.2)],.2,LG_) for k in range(1,4)]; line([(x-4.8,85.9),(x+4.8,81.1)],.2,LG_)
    # a supply rocket lifting off far away
    # stands built from white hull panels, with gold foil under the eaves and a comms mast at each end
    def arc(s,X):
        band(lambda x:ct(x)+2,upT,P2('#141c36','#3a404c'),1,4)
        for q in range(0,20):   # foil trusses and round ports
            x=X(q*17+3); t=ct(x)+13; b=upT(x); line([(x,t),(x,b)],1.6,LG_); line([(x-.5,t),(x-.5,b)],.5,LW); [line([(x,t+3),(x+d,t-1)],.9,GF) for d in(-8.5,8.5)]; [line([(x,b-3),(x+d,b)],.6,GF2) for d in(-6,6)]
            xx=X(q*17+11.5); y=(ct(xx)+13+upT(xx))/2+1; dot(xx,y,3.4,LG_); dot(xx,y,2.6,WN if not DAY else rgb('#41658c')); c.arc(xx,y,3.4,3.4,5.6); c.set_line_width(.5); c.set_source_rgb(*LW); c.stroke(); (not DAY) and rgl(xx,y,9,(1,.8,.45),.5)
        band(ct,lambda x:ct(x)+12.6,LW,1,4); shade(ct,lambda x:ct(x)+12.6,[(0,0),(.5,.05),(1,.45)]); cv(lambda x:ct(x)+12.8,1.3,GF); cv(lambda x:ct(x)+5.6,1.5,OR); cv(lambda x:ct(x)+7.6,.4,LK,.6); [line([(x,ct(x)),(x,ct(x)+12.4)],.3,LK,.55) for x in np.arange(3,W,17)]; [rect(x+2,ct(x)+9.2,3.6,1.4,LK,.55) for x in np.arange(3,W,17)]; cv(ct,1.1,WHT if DAY else rgb('#e6eeff'))
        for x in np.arange(11.5+17,W,68): y=ct(x); line([(x,y),(x,y-3.4)],.6,LG_); poly([(x-11,y-3),(x+9,y-7),(x+11,y-5),(x-9,y-1)],P2('#1d3c86','#27427a')); [line([(x-11+k*5,y-3-k*1),(x-9+k*5,y-1-k*1)],.25,LG_) for k in range(1,4)]
    def tower(s,X):
        a,b=X0-27,X0+3; t=23; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; w=(h_-l_)/2
        path((l_,bt),(l_,t+6),(l_,t+1,l_+4,t,l_+8,t),(h_-8,t),(h_-4,t,h_,t+1,h_,t+6),(h_,bt)); fill(lg(l_,0,h_,0,(0,LG_,1),(.28,LW,1),(.62,LW,1),(1,LG_ if DAY else LK,1))); [rect(l_,y,h_-l_,.35,LK,.5) for y in(44,58,72)]; rect(l_,35,h_-l_,2.2,OR); rect(l_,38,h_-l_,.6,LK,.5)
        for y in(50,64): [ (dot(m+d,y,3.0,LG_),dot(m+d,y,2.2,WN if not DAY else rgb('#41658c')),(not DAY) and rgl(m+d,y,8,(1,.8,.45),.5)) for d in(-8,0,8)]
        path((m-5,bt),(m-5,76),(m-5,73.6,m+5,73.6,m+5,76),(m+5,bt)); fill(GF2); path((m-4,bt),(m-4,76.6),(m-4,74.6,m+4,74.6,m+4,76.6),(m+4,bt)); fill(LK)
        rect(m-6,t-3.4,12,3.6,LG_); rect(m-6,t-3.4,12,.8,LW); [line([(m+d,t-3),(m+d*.2,t-18)],.55,LG_) for d in(-4,4)]; [line([(m-4+k*.8,t-4-k*3.6),(m+4-k*.95,t-7-k*3.6)],.35,LG_) for k in range(4)]; dot(m,t-18.6,1,(1,.35,.3)); rgl(m,t-18.6,6 if not DAY else 3,(1,.35,.3),.7)
        c.save(); c.translate(m-s*4,t-9); c.rotate(-s*.9); path((-6.6,0),(-4.6,4.4,4.6,4.4,6.6,0)); fill(LW); oval(0,0,6.6,1.5,LG_); line([(0,0),(0,-4.6)],.4,LG_); dot(0,-4.6,.6,OR); c.restore()
    def front(s,X): band(clubT,lowT,LW); shade(clubT,lowT,[(0,0),(1,.35)]); cv(lambda x:clubT(x)+4.6,1.1,OR); [line([(x,clubT(x)),(x,lowT(x))],.3,LK,.5) for x in np.arange(3,W,8.5)]; [dot(x+4.2,clubT(x)+2.2,.6,LK) for x in np.arange(3,W,8.5)]; cv(lambda x:ribT(x)-.3,.6,GF)
    def rim(): band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.7,LW); cv(lambda x:lowT(x)-2.6,.6,WHT if DAY else rgb('#e6eeff')); cv(lambda x:lowT(x)+.1,.6,OR); [rect(x,lowT(x)-1.9,2.4,1,LK,.5) for x in np.arange(2,W,8.5)]; [ (dot(x,lowT(x)-3.2,.7,(.6,.9,1)),(not DAY) and rgl(x,lowT(x)-3.2,5,(.4,.8,1),.6)) for x in range(X0+44,W-X0-40,34)]
    stands(arc,tower,front,P2('#141c36','#3a404c'),rim,bnk=(70,172),bh=12)
elif KIND=='yosemite':
    if not DAY: c.rectangle(270,10,550,60); fill(lg(0,8,0,60,(0,(.35,.45,.95),0),(1,(.50,.62,1),.30)))
    land(KIND)
    if DAY: birds([(520,24,1.1),(531,20,.9),(541,25.4,.8)],rgb('#3d4a58'))
    else:   # climbers' lamps part-way up El Capitan, and tents in the meadow
        for x,y in((372,31),(376,42),(388,37),(364,52),(352,36)): dot(x,y,.45,(1,.95,.8)); rgl(x,y,2.8,(1,.9,.6),.8)
    for x,y,co in((520,83.4,'#e8843a'),(527,84.6,'#f2b632'),(536,83,'#d8583a'),(511,85.2,'#5aa0c8')):
        a=rgb(co) if DAY else tuple(min(1,v*1.05+.1) for v in rgb(co)); (not DAY) and rgl(x,y-1,7,(1,.72,.36),.65); poly([(x-2.6,y),(x,y-3.2),(x+2.6,y)],a); poly([(x-.7,y),(x,y-2),(x+.7,y)],P2('#fff0b0','#3a2a22'))
    if not DAY: rgl(529,86.4,14,(1,.55,.2),.7); flame(529,86.6,1.1)
    # lodge stands: granite boulder piers, peeled-log beams and a low shake roof, a great sequoia beside each end
    G1,G2,G3,G4=[rgb(k) for k in (('#d9d2c6','#b0a89e','#7d766f','#474340') if DAY else ('#8d8ba4','#55557a','#33365a','#171a36'))]; T1,T2,T3=P2('#c07a4a','#c88a50'),P2('#7a4632','#99602f'),P2('#33201f','#583418'); SHK=[('#4a4250','#7d6a55'),('#3c3646','#6d5b48'),('#5a4e58','#8d7860'),('#352f42','#5d4c3c')]; GN=[P2(a,b) for a,b in(('#10302c','#2a5a38'),('#184038','#3a7044'),('#245046','#4f8650'))]
    def boulders(l_,h_,t,bt,seed,sz=3.4):
        q=random.Random(seed); rect(l_,t,h_-l_,bt-t,G4); y=t; 
        while y<bt:
            hh=q.uniform(.7,1.1)*sz; x=l_
            while x<h_-.6: w=min(q.uniform(1.0,2.0)*sz,h_-x); k=q.choice([G1,G2,G2,hz3(G1,G2,.5),hz3(G2,G3,.5)]); path((x+.25,y+hh*.5),(x+.2,y+.3,x+.5,y+.15,x+w*.4,y+.2),(x+w-.5,y+.1,x+w-.15,y+.4,x+w-.2,y+hh*.55),(x+w-.2,y+hh-.2,x+w*.6,y+hh-.1,x+w*.3,y+hh-.12),(x+.4,y+hh-.1,x+.25,y+hh*.9,x+.25,y+hh*.5)); fill(k); line([(x+w*.2,y+.55),(x+w*.7,y+.5)],.35,WHT,.35 if DAY else .16); x+=w
            y+=hh
    RF=lambda x:ct(x)-1; RB=lambda x:ct(x)+9.4
    def arc(s,X):
        band(RB,upT,P2('#1a1420','#4a3628'),1,4)
        for q in range(0,20):   # warm windows set in log walls
            x=X(q*17+11.5); y0=RB(x)+3.4; y1=upT(x)-2.6; rect(x-5.4,y0,10.8,y1-y0,T2); rect(x-4.6,y0+.9,9.2,y1-y0-1.4,P2('#ffc468','#5d7488')); [rect(x-4.6+k*3.05,y0+.9,.5,y1-y0-1.4,T3) for k in(1,2)]; rect(x-4.6,(y0+y1)/2,9.2,.45,T3); (not DAY) and rgl(x,(y0+y1)/2,12,(1,.70,.32),.55)
        for q in range(0,20):
            x=X(q*17+3); t=RB(x)+.6; b=upT(x)+.3
            if q%2==0: boulders(x-3,x+3,t+3,b,q,2.6)
            else: shaft(x,1.7,t,b,T1,T2,T3); [line([(x-1.7,yy),(x+1.7,yy+.3)],.2,T3,.6) for yy in np.arange(t+3,b,3.1)]
            for d in(-7,7): line([(x+d*.18,t+6.6),(x+d,t+1)],1.2,T2); line([(x+d*.18-.3,t+6.4),(x+d-.3,t+.8)],.35,T1)
        cv(lambda x:RB(x)+1.4,2.5,T2); cv(lambda x:RB(x)+.7,.7,T1); cv(lambda x:RB(x)+2.8,.5,T3,.8); [ (dot(x,RB(x)+1.4,1.5,T1),dot(x,RB(x)+1.4,.9,T2),dot(x,RB(x)+1.4,.4,T3)) for x in np.arange(3,W,8.5)]
        band(RF,RB,P2('#3c3646','#6d5b48'),1,3); q=random.Random(5+s)
        for k in range(5):
            f=mix(RF,RB,k/5); 
            for x in np.arange(-3+(k%2)*1.4,W,2.8): y=f(x+1.4); rect(x+.1,y,2.6,2.3,rgb(q.choice(SHK)[1 if DAY else 0])); rect(x+.1,y+1.9,2.6,.45,(0,0,0),.28)
        for _ in range(120): x=q.uniform(0,W); y=RF(x)+q.uniform(1,9); dot(x,y,q.uniform(.5,1.3),q.choice(GN),.7)
        cv(lambda x:RF(x)-.2,1.5,T2); cv(lambda x:RF(x)-.7,.5,T1)
    def sequoia(x,y,h,w,seed):
        q=random.Random(seed); A_,B_,D_=P2('#8a4a44','#b5683f'),P2('#5a2c34','#8a4527'),P2('#2a1420','#54260f'); path((x-w*1.7,y),(x-w*1.05,y-h*.10,x-w,y-h*.3,x-w*.72,y-h),(x+w*.72,y-h),(x+w,y-h*.3,x+w*1.05,y-h*.10,x+w*1.7,y)); fill(lg(x-w,0,x+w,0,(0,B_,1),(.3,A_,1),(.7,B_,1),(1,D_,1)))
        for u in np.linspace(-.9,.9,9): c.move_to(x+u*w*1.5,y); c.curve_to(x+u*w*1.0,y-h*.12,x+u*w*.95,y-h*.4,x+u*w*.68,y-h); c.set_line_width(q.uniform(.3,.8)); c.set_source_rgba(*(D_ if q.random()<.6 else A_),.6); c.stroke()
        path((x-w*.5,y),(x-w*.5,y-h*.10,x-.1*w,y-h*.16,x,y-h*.17),(x+.2*w,y-h*.15,x+w*.35,y-h*.08,x+w*.35,y)); fill(D_)
        for k in range(150):
            u=q.random(); yy=y-h*(.60+.52*u); R_=w*(3.0*(1-u)**.7+.5); px=x+q.uniform(-1,1)*R_; oval(px,yy+abs(px-x)*.12,q.uniform(1.4,2.8),q.uniform(.8,1.6),GN[0] if px>x else GN[q.choice([0,1,1,2])])
        for k in range(46): u=q.random(); yy=y-h*(.62+.5*u); R_=w*(2.4*(1-u)**.7+.4); px=x-q.random()*R_; oval(px,yy,q.uniform(.8,1.5),q.uniform(.4,.8),GN[2])
    def tower(s,X):
        a,b=X0-31,X0-2; t=12; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2
        for k in range(4): w=(h_-l_)/2*(.62+.13*k); y0=t+k*(bt-t)/4; boulders(m-w,m+w,y0,y0+(bt-t)/4+.6,20+k,4.0)
        c.rectangle(l_-1,t,h_-l_+2,bt-t); fill(lg(l_,0,h_,0,(0,(1,1,.9),.10),(.5,(1,1,1),0),(1,(0,0,0),.16))) if 0 else c.new_path()
        archp(m,5.6,56,bt-8); fill(G1); archp(m,4.4,57.4,bt-8); fill(P2('#3a1410','#2a1c18')); (not DAY) and (flame(m,bt-9,3.4),rgl(m,bt-14,24,(1,.55,.2),.45)); rect(m-7,bt-8.6,14,1.6,G1)
        [rect(m-w,y,2*w,1.4,T2) or rect(m-w,y,2*w,.4,T1) for w,y in((10.5,31),(12.4,50.6))]; rect(m-10.2,t-2,20.4,2.6,G1); rect(m-7.6,t-4.2,15.2,2.4,G3); (not DAY) and rgl(m,t-4,8,(1,.6,.3),.4)
        sequoia(X(X0+11),bt+.4,86,3.4,9)
    def front(s,X): band(clubT,lowT,T2); [line([(x,clubT(x)),(x,lowT(x))],.4,T3,.8) for x in np.arange(0,W,3.4)]; [line([(x+.7,clubT(x)+.4),(x+.7,lowT(x)-.4)],.3,T1,.6) for x in np.arange(0,W,3.4)]; cv(lambda x:clubT(x)+.6,1.5,T1); cv(lambda x:clubT(x)+1.6,.4,T3); cv(lambda x:ribT(x)-.3,.7,T1)
    def rim():
        q=random.Random(3); band(lambda x:lowT(x)-2.8,lambda x:lowT(x)+.7,G4); x=-2
        while x<W: w=q.uniform(2.8,5.4); y=lowT(x+w/2); oval(x+w/2,y-1.2,w/2-.1,1.6,q.choice([G1,G2,G2,G3])); line([(x+w*.3,y-2.2),(x+w*.6,y-2.3)],.3,WHT,.4 if DAY else .18); x+=w
        for x in range(X0+50,W-X0-46,17): y=lowT(x)-2.6; line([(x,y),(x,y-3.6)],1,T2)
        region([(X0+32,0),(W-X0-32,0),(W-X0-32,140),(X0+32,140)]); cv(lambda x:lowT(x)-5.8,1.1,T2); cv(lambda x:lowT(x)-6.1,.35,T1); c.restore()
    stands(arc,tower,front,P2('#1a1420','#4a3628'),rim,bnk=(70,172),bh=9)
elif KIND=='dubai':
    haze=(.95,.90,.80) if DAY else (.40,.26,.50)
    if not DAY: c.rectangle(280,4,530,78); fill(lg(0,6,0,80,(0,(.42,.30,.85),0),(1,(1,.52,.36),.62)))
    else: c.rectangle(280,30,530,52); fill(lg(0,30,0,80,(0,haze,0),(1,haze,.72)))
    def windows(x,y0,w,y1,q,dx=1.8,dy=2.3,p=.55,a=1):
        for y in np.arange(y0,y1-1,dy):
            for xx in np.arange(x,x+w-.7,dx): (rect(xx,y,1.05,1.2,q.choice(LAMP),q.uniform(.5,1)*a) if q.random()<p else None) if not DAY else rect(xx,y,1.05,1.4,rgb('#5f8aa8'),.55*a)
    GLS=['#8fb8cc','#a9c8d4','#7ea8c0','#c4d4d6','#b8a98c','#d9c9a8'] if DAY else ['#241f52','#2e2860','#1c1a48','#3a2f66','#40325c','#2a2456']
    def tw(x,w,h,k,q,t=0,kind=''):
        co=hz3(rgb(GLS[k%6]),haze,t); sd=tuple(v*.74 for v in co); y=HZ-h; rect(x,y,w*.68,h+1,co); rect(x+w*.68,y,w*.32,h+1,sd); windows(x+.8,y+2,w*.68-1,HZ,q,a=1-t); windows(x+w*.68+.4,y+2,w*.32-.4,HZ,q,p=.4,a=.8-t*.8); rect(x,y,.5,h,WHT,.45 if DAY else .16)
        if kind=='peak': poly([(x,y),(x+w*.68,y-w*.9),(x+w,y)],co); poly([(x+w*.68,y-w*.9),(x+w,y),(x+w*.68,y)],sd)
        if kind=='curve': path((x,y+.2),(x,y-w*.9,x+w*.6,y-w*1.1,x+w,y-w*1.2),(x+w,y+.2)); fill(co)
        if kind=='mast': line([(x+w*.5,y),(x+w*.5,y-8)],.5,sd)
        if kind=='dome': path((x,y+.2),(x,y-w*.8,x+w,y-w*.8,x+w,y+.2)); fill(co); line([(x+w*.5,y-w*.6),(x+w*.5,y-w*1.1)],.4,P2('#ffd68a','#e2b64a'))
    q=random.Random(8)
    for lay,(h0,h1,t) in enumerate(((9,24,.62),(8,22,.36))):
        x=286
        while x<802: w=q.uniform(5,9.5); m=x+w/2; k=1+.55*math.exp(-((m-556)/46)**2)+.75*math.exp(-((m-770)/36)**2)+.25*math.exp(-((m-452)/26)**2); k*=.62 if 620<m<720 or m<400 else 1; tw(x,w,q.uniform(h0,h1)*k,q.randrange(6),q,t,q.choice(['','','peak','curve','mast'])); x+=w+q.uniform(-.3,1.8)
    for a_ in((470,8,26,1,'peak'),(483,9,31,0,''),(496,8,25,4,'dome'),(509,10,35,2,'curve'),(522,8,29,5,'dome'),(533,9,38,3,'peak'),(574,9,40,1,'curve'),(586,8,30,4,'dome'),(597,10,34,2,'mast'),(610,9,26,0,''),(622,8,20,5,'dome'),(738,8,38,2,'dome'),(748,8,46,4,'peak'),(770,9,51,1,'dome'),(781,8,43,3,'curve'),(791,9,36,5,'peak')): tw(*a_[:4],q,0,a_[4])
    GD,GD2=P2('#ffdc94','#f0c860'),P2('#a8743a','#c4943a'); SL,SL2,SL3=P2('#cfd8f6','#eef5f8'),P2('#6f78b8','#a9c2d0'),P2('#2c2c66','#5f8098')
    # the golden frame
    x=350; (not DAY) and rgl(x,62,26,(1,.8,.4),.45); [rect(x+d,HZ-27,5,27,GD) or rect(x+d+3.2,HZ-27,1.8,27,GD2) for d in(-11,6)]; rect(x-11,HZ-27,22,4.4,GD); rect(x-11,HZ-23.4,22,.8,GD2); [line([(x+d+k*1.2,HZ-26.6),(x+d+k*1.2,HZ-.5)],.2,GD2,.8) for d in(-10.6,6.4) for k in range(4)]; [dot(x-9+k*2.2,HZ-25,.5,GD2) for k in range(9)]
    # a silver ring of a museum on its green mound
    x=402; path((x-15,HZ+1),(x-12,HZ-3.6,x-7,HZ-4.6,x,HZ-4.6),(x+7,HZ-4.6,x+12,HZ-3.6,x+15,HZ+1)); fill(P2('#1c4a44','#6fa05a')); (not DAY) and rgl(x,HZ-13,20,(.8,.85,1),.5); c.save(); c.translate(x,HZ-12.6); c.rotate(-.10); c.set_fill_rule(1); c.save(); c.scale(11.4,9.4); c.arc(0,0,1,0,7); c.restore(); c.save(); c.translate(1.4,-1.2); c.scale(5.6,4.8); c.new_sub_path(); c.arc(0,0,1,0,7); c.restore(); fill(lg(-11,-8,10,8,(0,SL,1),(.5,SL2,1),(1,SL3,1))); c.set_fill_rule(0)
    for k in range(17): a_=k*.37; rr=.74+.05*math.sin(k*2.1); px,py=math.cos(a_)*11.4*rr+.4,math.sin(a_)*9.4*rr-.4; c.move_to(px-1.5,py); c.curve_to(px-.6,py-1.5,px+.5,py+1.3,px+1.6,py-.5); c.set_line_width(.42); c.set_source_rgb(*P2('#fff0c0','#3f5f76')); c.stroke()
    c.restore()
    for x,h,m in((436,37,1),(449,31,-1)): poly([(x-5,HZ),(x-5,HZ-h*(.80 if m>0 else 1)),(x+5,HZ-h*(1 if m>0 else .80)),(x+5,HZ)],SL2); poly([(x+1.6,HZ),(x+1.6,HZ-h*(.94 if m>0 else .87)),(x+5,HZ-h*(1 if m>0 else .80)),(x+5,HZ)],SL3); [rect(x-4.6,y,6,.7,P2('#ffdca0','#6d8ca4'),.75) for y in np.arange(HZ-h*.72,HZ-2,2.3)]; px=x+5*m; line([(px,HZ-h),(px,HZ-h-8)],.6,SL)
    # the tallest tower: bundled wings that step back in a spiral up to a needle
    x=556; (not DAY) and (rgl(x,40,52,(.85,.80,1),.42),rgl(x,72,30,(1,.8,.5),.5))
    st=[(9.6,79,60),(8.4,66,50),(7.2,56,41),(6,46,33),(4.8,38,26.6),(3.6,31,21),(2.5,25,16),(1.6,19,12)]
    for k,(w,yb,yt) in enumerate(st):
        for d,ww,dy,co in((-w*.62,w*.40,3.4*(k%2),SL),(w*.62,w*.40,3.4*((k+1)%2),SL3),(0,w*.52,-1.2,SL2)):
            rect(x+d-ww,yt+dy,2*ww,yb-yt-dy+1,co); path((x+d-ww,yt+dy+.2),(x+d-ww,yt+dy-1.5,x+d+ww,yt+dy-1.5,x+d+ww,yt+dy+.2)); fill(co)
    for k,(w,yb,yt) in enumerate(st): [rect(x+u*w,yt+3,.28,yb-yt-2,P2('#22205a','#5f8098'),.55) for u in(-.86,-.62,-.38,-.14,.14,.38,.62,.86)]; rect(x-w,yt+4,2*w,.7,P2('#fff0c8','#6d8ca4'),.8)
    if not DAY: [rect(x+r.uniform(-1,1)*(1.4+7.4*(y-14)/62)-.4,y,.85,.9,r.choice(LAMP),r.uniform(.6,1)) for y in np.arange(20,78,.42)]
    poly([(x-1.1,13),(x+1.1,13),(x+.22,2.4),(x-.22,2.4)],SL); line([(x,3),(x,.4)],.4,SL); (not DAY) and (dot(x,1.6,.6,WHT),rgl(x,2,7,(.9,.92,1),.9))
    # the sail-shaped hotel on its own small island, and the wave-shaped one behind it
    path((694,HZ+.4),(696,HZ-9,704,HZ-17,716,HZ-17.6),(724,HZ-17.6,730,HZ-12,733,HZ+.4)); fill(SL2); [c.move_to(697+k*.4,HZ-1.6-k*2) or c.curve_to(702,HZ-9-k*1.5,710,HZ-10-k*1.3,729-k*1.5,HZ-2-k*1.8) or c.set_line_width(.5) or c.set_source_rgba(*P2('#ffdca0','#5f8098'),.8) or c.stroke() for k in range(6)]
    def sailh(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(2,-20,30,(.75,.85,1),.62); line([(-8.4,0),(-8.4,-45)],1.3,SL); 
        path((-8,-1),(-8,-41),(2,-36,10,-20,11.4,-1)); fill(lg(-8,0,11,0,(0,P2('#e8f0ff','#ffffff'),1),(.55,P2('#93a4e0','#dfeaf0'),1),(1,P2('#4a4f9c','#93b0c4'),1)))
        for k in range(11): y0=-3.4-k*3.3; u=1-(k*3.3+3)/41; line([(-7.8,y0),(-8+18.6*u**.62,y0+.6)],.42,P2('#5a62ac','#8fa9ba'),.85)
        [c.move_to(-7.4+d*4.4,-1) or c.curve_to(-7.2+d*4.6,-14,-7.6+d*2.8,-28,-8,-39+d*2) or c.set_line_width(.35) or c.set_source_rgba(*P2('#5a62ac','#8fa9ba'),.8) or c.stroke() for d in(1,2,3)]
        c.move_to(-8,-41.4); c.curve_to(3,-36.4,11.4,-20,12.6,-.6); c.set_line_width(1.2); c.set_source_rgb(*SL); c.stroke(); line([(-8.4,-45),(-8.4,-52)],.5,SL); line([(-8.4,-44),(-1,-37)],.5,SL); [line([(-8.4,-12-k*11),(3+(-2.2*k),-15-k*10)],.5,SL,.9) for k in range(3)]
        oval(-13.4,-36.6,4.2,.9,SL2); oval(-13.4,-37,4.2,.8,SL); line([(-9,-36.8),(-13,-33.4)],.6,SL2); poly([(-13,0),(15,0),(17,2.4),(-15,2.4)],P2('#6d5a78','#e6d2a4')); c.restore()
    sailh(660,HZ+3.6,1.16)
    # the twisted tower at the marina
    x=759; h=57
    for k in range(30): u=k/29; y=HZ-h*u-1.95; w=4.3*(.86+.2*abs(math.cos(u*1.57))); sh=math.sin(u*1.57)*1.6; rect(x-w+sh,y,2*w,2.0,SL2); e=w*(1-2*u*.62); rect(x+sh+e*.5 if e>-w else x+sh,y,max(.4,w-e*.5),2.0,SL3,.8); rect(x-w+sh,y,2*w,.35,SL,.7); (not DAY) and [r.random()<.45 and rect(x-w+sh+.6+j*1.6,y+.6,.9,.9,r.choice(LAMP),.85) for j in range(5)]
    # beach, palms and the sea
    rect(280,HZ-.8,530,3.2,P2('#6a5470','#f0dcae')); rect(280,HZ+1.6,530,.7,P2('#a88aa0','#fff6de')); 
    for x in np.arange(290,802,4.6):
        if not(642<x<684) and r.random()<.75: palm(x+r.uniform(-1.6,1.6),HZ+1,r.uniform(4,7),r.uniform(-1,1),.16,False,int(x))
    water(HZ+2.2,92,((0,'#33285e','#6fd6d0'),(.4,'#1f2050','#2fb0c0'),(1,'#141842','#1f8fb4')),n=560,g=(('#5a4a90','#141440','#8a6aa0'),('#d8fff6','#1f86a4','#ffffff','#3fc4cc')))
    if not DAY: shimmer([(x_,co) for x_,co in [(556,(1,.92,.8)),(553,(.9,.86,1)),(559,(1,.92,.8)),(660,(.8,.88,1)),(655,(.8,.88,1)),(666,(1,.9,.7)),(350,(1,.82,.45)),(402,(.9,.9,1)),(759,(1,.88,.6))]*2+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(44)]],HZ+3)
    path((637,HZ+6.4),(644,HZ+4.2,674,HZ+4.2,685,HZ+6.4),(676,HZ+8,646,HZ+8,637,HZ+6.4)); fill(P2('#8a7288','#f0dcae')); line([(637,HZ+5.4),(610,HZ+2)],1.1,P2('#a894a8','#e8dcc4')); [palm(x,HZ+6.2,5,.6,.15,False,int(x)) for x in(641,646,678,682)]
    def dhow(x,y,s,m=1):
        c.save(); c.translate(x,y); c.scale(s*m,s); H1_,H2_=P2('#5a3548','#9a5c30'),P2('#33203a','#5f3519'); path((-13,-3.4),(-9,-1.4,5,-1.6,14,-5.6),(11,-.6,7,1.4,2,1.4),(-6,1.4,-11,.4,-13,-3.4)); fill(H1_); line([(-13,-3.4),(-6,-1.7),(3,-1.9),(14,-5.6)],.7,P2('#c9946a','#e2b070')); rect(-11,-6,5,3.4,H2_); rect(-10.4,-5.4,3.8,1.4,P2('#ffcf80','#f0dcae')); line([(1,-1.6),(2.2,-19)],.6,H2_); line([(-7.4,-5.4),(11.6,-21.6)],.5,H2_); path((-7,-5.2),(3,-9,9,-15,11.4,-21),(12,-13,11,-7,8.6,-3.6),(3,-5.4,-3,-5.6,-7,-5.2)); fill(P2('#d8bccc','#fff4dc')); path((2,-8.4),(7,-11.6,10,-16,11.2,-20.4),(11.8,-13,10.9,-7.4,8.6,-3.8),(6,-5,4,-5.4,2,-5.4)); fill(P2('#a88aa8','#e6d2ac'),.8); c.restore()
    dhow(478,88.6,.80); dhow(592,86.6,.5,-1); dhow(728,88.4,.66,-1); dhow(384,87,.46)
    poly([(518,87.6),(546,87.6),(549,85.4),(520,85.8)],P2('#c4c8ec','#ffffff')); rect(526,83.4,14,2.2,P2('#9aa0d0','#f0f4f6')); rect(527,83.9,12,.9,P2('#ffdf9c','#38506a')); rect(530,81.6,7,1.9,P2('#c4c8ec','#ffffff'))
    # pale stone stands: pointed arches filled with carved lattice, and a wind tower at each end
    S1,S2,S3,S4=[rgb(k) for k in (('#fff8e6','#ecd9b2','#c0a070','#7a5c3a') if DAY else ('#ffd9a0','#a8785c','#5f4358','#241c38'))]; TQ,TQ2=P2('#3fb8c0','#2fa0a8'),P2('#1f5a78','#1d6f80')
    def lattice(x0,x1,y0,y1,st=2.5):
        for a_ in np.arange(x0-(y1-y0),x1+(y1-y0),st): line([(a_,y0),(a_+(y1-y0),y1)],.42,S1,.95); line([(a_,y1),(a_+(y1-y0),y0)],.42,S1,.95)
    TP=lambda x:ct(x)+4
    def arc(s,X):
        band(TP,upT,S2,1,4)
        for q_ in range(0,20):
            x=X(q_*17+11.5); t=TP(x)+3.4; b=upT(x)-.2; archp(x,7.2,t-1.1,b,.55); fill(S1); archp(x,6.1,t,b,.55); fill(lg(0,t,0,b,(0,P2('#c0703a','#3f5a72'),1),(1,P2('#ffcf80','#8fa8ac'),1))); c.save(); archp(x,6.1,t,b,.55); c.clip(); lattice(x-6.2,x+6.2,t,t+10.6); rect(x-6.2,t+10.6,12.4,.8,S1); c.restore(); (not DAY) and rgl(x,b-6,13,(1,.72,.34),.5)
            xx=X(q_*17+3); y=TP(xx)+5; poly([(xx,y-2.3),(xx+1.5,y),(xx,y+2.3),(xx-1.5,y)],TQ); poly([(xx,y-1),(xx+.7,y),(xx,y+1),(xx-.7,y)],GD); shaft(xx,1.1,y+3.6,upT(xx),S1,S2,S4); rect(xx-2,y+3,4,1,S1)
        band(lambda x:TP(x)-3,lambda x:TP(x)+1.4,S2,1,4); cv(lambda x:TP(x)+1.5,.6,S4,.5); cv(lambda x:TP(x)-3,.8,S1)
        for i,x in enumerate(np.arange(-1,W,4.25)): y=TP(x+2)-.8; poly([(x+2,y-1.5),(x+3.6,y),(x+2,y+1.5),(x+.4,y)],TQ if i%2 else GD)
        for x in np.arange(-1,W+4,4.25): y=TP(x+2)-3; path((x+.3,y),(x+.3,y-2.2),(x+.6,y-3.6,x+1.5,y-4.2,x+2.1,y-5.2),(x+2.7,y-4.2,x+3.6,y-3.6,x+3.9,y-2.2),(x+3.9,y)); fill(S1); path((x+2.1,y),(x+2.1,y-5.2),(x+2.7,y-4.2,x+3.6,y-3.6,x+3.9,y-2.2),(x+3.9,y)); fill(S3,.55)
    def tower(s,X):
        a,b=X0-29,X0+4; t=10; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; rect(l_,t,h_-l_,bt-t,S2); c.rectangle(l_,t,h_-l_,bt-t); fill(lg(l_,0,h_,0,(0,(1,1,.9),.30),(.5,(1,1,1),0),(1,(0,0,0),.26)))
        if not DAY: c.rectangle(l_,t,h_-l_,bt-t); fill(lg(0,t,0,bt,(0,(.05,.03,.15),.42),(1,(1,.7,.3),.25)))
        for k in range(4): x=l_+4.2+k*(h_-l_-8.4)/3; archp(x,2.9,t+4.6,t+30,.5); fill(S1); archp(x,2.1,t+5.6,t+29.4,.5); fill(P2('#3a2238','#6d5138')); [line([(x-2.1,yy),(x+2.1,yy)],.4,S2) for yy in(t+17,t+18.2)]
        [ (line([(l_-3.6,yy),(h_+3.6,yy)],1.2,P2('#4a2f2c','#7a5230')),[dot(l_-3.6,yy,.7,S4),dot(h_+3.6,yy,.7,S4)]) for yy in(t+12,t+25)]
        rect(l_-1.4,t+31.6,h_-l_+2.8,1.6,S1); rect(l_-1.4,t+33.2,h_-l_+2.8,.6,S4,.5); archp(m,7.4,t+38,t+63,.5); fill(S1); archp(m,6.2,t+39.4,t+63,.5); fill(P2('#e08a40','#55708a')); c.save(); archp(m,6.2,t+39.4,t+63,.5); c.clip(); lattice(m-6.4,m+6.4,t+39,t+64,2.9); c.restore(); (not DAY) and rgl(m,t+54,18,(1,.7,.32),.5)
        rect(l_-1,t+66,h_-l_+2,1.2,S1); [poly([(x,t+68.6),(x+1.7,t+70.4),(x,t+72.2),(x-1.7,t+70.4)],TQ if i%2 else GD) for i,x in enumerate(np.linspace(l_+3,h_-3,8))]
        rect(l_-1.4,t-.6,h_-l_+2.8,2,S1); [ (path((x-1.6,t-.6),(x-1.6,t-2.6),(x-1.2,t-4,x-.4,t-4.6,x,t-5.6),(x+.4,t-4.6,x+1.2,t-4,x+1.6,t-2.6),(x+1.6,t-.6)),fill(S1)) for x in np.linspace(l_+1,h_-1,7)]
        palm(X(X0+17),bt,30,3*s,.60,True,5); palm(X(X0+24),bt,21,-3*s,.48,True,8)
    def front(s,X): band(clubT,lowT,S2); cv(lambda x:clubT(x)+.4,.9,S1); cv(lambda x:ribT(x)-.3,.6,GD); [ (poly([(x,clubT(x)+1.9),(x+2.5,clubT(x)+4.5),(x,clubT(x)+7.1),(x-2.5,clubT(x)+4.5)],TQ if i%2 else TQ2),poly([(x,clubT(x)+3.1),(x+1.3,clubT(x)+4.5),(x,clubT(x)+5.9),(x-1.3,clubT(x)+4.5)],GD)) for i,x in enumerate(np.arange(4,W,8.5))]
    def rim(): band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.7,S2); cv(lambda x:lowT(x)-2.6,.7,S1); cv(lambda x:lowT(x)+.8,.4,S4,.7); [poly([(x,lowT(x)-2.1),(x+1.3,lowT(x)-1),(x,lowT(x)+.1),(x-1.3,lowT(x)-1)],TQ if i%2 else GD) for i,x in enumerate(np.arange(1,W,4.25))]
    stands(arc,tower,front,P2('#33223a','#7a6248'),rim,bnk=(70,172),bh=12)
elif KIND=='swissalps':
    if not DAY: c.rectangle(270,10,550,75); fill(lg(0,10,0,80,(0,(.35,.45,.95),0),(1,(.62,.55,.95),.34)))
    land(KIND)
    WD,WD2,WD3,PL,PL2,SR=P2('#7a4a3a','#9a6236'),P2('#4a2c30','#6d4122'),P2('#c08a5a','#c99054'),P2('#d8c4b8','#fffaf0'),P2('#8a7a94','#d8cfc4'),P2('#5a6694','#8d939c'); SR2=P2('#36406c','#676d78'); RED,RED2=P2('#c8404a','#d8342f'),P2('#7a2434','#9c2420'); GLW=(1,.82,.45) if not DAY else rgb('#4a6a86'); FL=[P2(a,b) for a,b in(('#e8586c','#e8384a'),('#ff8a9c','#ff6a78'),('#d8a0c8','#ffffff'))]
    def chalet(x,y,s,sd=0):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-4,12,(1,.72,.35),.5); rect(-6,-4,12,4,PL); rect(2.6,-4,3.4,4,PL2); rect(-6,-8.4,12,4.6,WD); poly([(-6,-8.2),(0,-12.2),(6,-8.2)],WD); [line([(-6,-8+k*1.0),(6,-8+k*1.0)],.18,WD2,.7) for k in range(5)]; rect(-6.9,-4.6,13.8,.9,WD2); [rect(-6.6+k*1.1,-5.8,.4,1.5,WD3) for k in range(13)]; [dot(-6.2+k*.95,-5.7,.5,FL[k%3]) for k in range(14)]
        [rect(d,-7.4,1.7,1.5,GLW) for d in(-4.2,-.85,2.5)]; [rect(d,-3,1.6,1.7,GLW) for d in(-4.2,2.4)]; rect(-1,-3.2,2,3.2,WD2); rect(-.7,-10.2,1.4,1.2,GLW); poly([(-8.2,-6.9),(0,-13.4),(8.2,-6.9),(7.5,-6.1),(0,-12),(-7.5,-6.1)],SR); poly([(0,-13.4),(8.2,-6.9),(7.5,-6.1),(0,-12)],SR2); rect(3,-13,1.3,3,PL2); c.restore()
    def church(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-12,22,(1,.80,.5),.5); rect(-1,-9,17,9,PL); rect(-1,-3,17,3,PL2,.6); poly([(-2,-8.6),(1.6,-14),(15,-14),(17.6,-8.6)],SR); poly([(-2,-8.6),(17.6,-8.6),(17.4,-8),(-1.8,-8)],SR2); [ (archp(d,1.1,-7.2,-2.4,.5),fill(GLW)) for d in(3.4,7.4,11.4)]; rect(-7,-19,7,19,PL); rect(-2,-19,2,19,PL2); dot(-3.6,-15.6,1.9,P2('#ffe9b8','#fffdf4')); c.arc(-3.6,-15.6,1.9,0,7); c.set_line_width(.35); c.set_source_rgb(*WD2); c.stroke(); line([(-3.6,-15.6),(-3.6,-16.9)],.3,WD2); line([(-3.6,-15.6),(-2.7,-15.2)],.3,WD2); [ (archp(d,.7,-12.4,-9.4),fill(P2('#3a2a44','#5a5058'))) for d in(-4.8,-2.4)]; poly([(-7.8,-18.8),(-3.5,-34),(.8,-18.8)],RED); poly([(-3.5,-34),(.8,-18.8),(-2.4,-18.8)],RED2); line([(-3.5,-33.6),(-3.5,-37)],.4,P2('#ffd68a','#e2b64a')); line([(-4.5,-35.8),(-2.5,-35.8)],.4,P2('#ffd68a','#e2b64a')); c.restore()
    # a stone viaduct with the little red train crossing it
    VA,VB=P2('#a89cac','#d8d0c2'),P2('#5a5472','#9c958a'); vy=79.2; vx0,vx1=598,734
    for k in range(9): x=vx0+7+k*15; rect(x+5.5,vy,3.6,14,VA); rect(x+7.8,vy,1.3,14,VB)
    for k in range(9): x=vx0+7+k*15; path((x-6.2,vy),(x-6.2,vy+7),(x-5.7,vy+7),(x-5.7,vy+1.4,x+5.7,vy+1.4,x+5.7,vy+7),(x+6.2,vy+7),(x+6.2,vy)); fill(VA); c.move_to(x-5.7,vy+7); c.curve_to(x-5.7,vy+1.4,x+5.7,vy+1.4,x+5.7,vy+7); c.set_line_width(.4); c.set_source_rgb(*VB); c.stroke()
    rect(vx0-4,vy-1.6,vx1-vx0+8,2.2,VA); rect(vx0-4,vy-1.6,vx1-vx0+8,.5,PL); rect(vx0-4,vy+.4,vx1-vx0+8,.4,VB)
    for k in range(4): x=622+k*17; path((x-8,vy-1.7),(x-8,vy-6.4),(x-7.6,vy-7.6,x-6,vy-7.8,x-5,vy-7.8),(x+7,vy-7.8),(x+8,vy-7.6,x+8.2,vy-7,x+8.2,vy-6.4),(x+8.2,vy-1.7)); fill(RED); rect(x-8,vy-2.8,16.2,.7,RED2); rect(x-7.6,vy-8.1,15.4,.7,PL2); [rect(x-7+j*2.6,vy-6.4,1.9,2.1,GLW) for j in range(6)]; [dot(x+d,vy-1.4,.7,WD2) for d in(-5.6,-4,4,5.6)]
    (not DAY) and rgl(692,vy-4,14,(1,.9,.6),.5)
    for a_ in((456,88.4,.95),(470,89.2,1.1),(488,88,.9),(523,89.4,1.15),(541,88.2,.95),(557,89.2,1.0),(574,88.4,.86),(408,87.4,.8),(424,88.8,.95),(752,87.6,.8),(768,88.8,1.0),(341,88.4,.9),(358,87.2,.76)): chalet(*a_)
    church(505,89.6,1.0)
    def cow(x,y,s,m=1): c.save(); c.translate(x,y); c.scale(s*m,s); a,b=P2('#c0b4c4','#fff8ee'),P2('#5a3a44','#8a4f2c'); [rect(d,-1.8,.6,1.8,b) for d in(-2.4,-1.5,1.3,2.1)]; path((-3,-1.6),(-3.3,-4.2,-1.6,-4.4,0,-4.3),(2,-4.3,3.2,-4,3,-1.6)); fill(a); oval(-.8,-3.2,1.2,.9,b); oval(1.9,-2.8,.8,.8,b); path((-2.8,-4),(-4.6,-5.2,-5.2,-3.8,-5,-2.9),(-4,-2.6,-3.2,-2.8,-2.8,-3)); fill(b); dot(-3.6,-2.2,.42,P2('#ffd68a','#f0b63a')); c.restore()
    for a_ in((382,87.4,.9),(391,88.8,1.05,-1),(373,89.2,1.0),(440,85.6,.6),(586,86.2,.62,-1),(782,87,.8,-1),(318,88.6,.9),(745,84.8,.55)): cow(*a_)
    # whitewashed stands: painted shutters, flower boxes, carved balconies under broad stone-tile gables, and a clock tower
    tri=lambda x:1-abs(((x-544+34)%68)-34)/34; RT=lambda x:ct(x)+3.4-13*tri(x); RB=lambda x:RT(x)+3.4
    def arc(s,X):
        band(RB,upT,PL,1,1); band(lambda x:RB(x),lambda x:RB(x)+3.4,(0,0,0),.20,1)
        for q in range(-9,10):   # each gable: a timbered peak, a balcony with flowers, two shuttered windows
            xm=544+q*68; yb=upT(xm); yl=ct(xm)+13; region([(xm-33.5,RB(xm-33.5)),(xm,RB(xm)),(xm+33.5,RB(xm+33.5)),(xm+33.5,yl+1),(xm-33.5,yl+1)]); rect(xm-34,yl-26,68,27,WD); [line([(xm-34,yl-k*1.5),(xm+34,yl-k*1.5)],.22,WD2,.7) for k in range(18)]; c.restore()
            [line([(xm+d*34,RB(xm+d*34)+1),(xm,RB(xm)+1)],1.3,WD2) for d in(-1,1)]; rect(xm-4,yl-9.4,8,5.6,PL); rect(xm-3.2,yl-8.8,6.4,4.6,GLW); line([(xm,yl-8.8),(xm,yl-4.2)],.5,PL); (not DAY) and rgl(xm,yl-6,12,(1,.75,.38),.5)
            for d in(-22,22): xx=xm+d; sl=(ct(xx)-ct(xm))
            for x in np.arange(xm-33,xm+33,1.9): y=ct(x)+13.4; rect(x,y-3.4,.95,3.8,WD3)
            region([(xm-34,-10),(xm+34,-10),(xm+34,140),(xm-34,140)]); cv(lambda x:ct(x)+9.8,1,WD2,1,xm-34,xm+34); cv(lambda x:ct(x)+14,1.5,WD2,1,xm-34,xm+34); [dot(x,ct(x)+9.0+(i%2)*.5,.95,FL[i%3]) for i,x in enumerate(np.arange(xm-33,xm+33,1.5))]; [dot(x,ct(x)+10.1,.6,P2('#1f4a38','#3f8a45')) for x in np.arange(xm-33,xm+33,1.7)]; c.restore()
            for d in(-25.5,-8.5,8.5,25.5):
                xx=xm+d; t=ct(xx)+17; b=upT(xx)-1.8; 
                if b-t<3: continue
                rect(xx-2.6,t,5.2,b-t,WD2); rect(xx-2.1,t+.5,4.2,b-t-1,GLW); line([(xx,t),(xx,b)],.4,PL); [rect(xx+e,t,1.9,b-t,RED) or rect(xx+e+.4,t+.6,1.1,b-t-1.2,RED2,.6) for e in(-4.7,2.8)]; (not DAY) and rgl(xx,(t+b)/2,7,(1,.75,.38),.4)
        band(RT,RB,SR,1,1); [line([(x,RT(x)),(x,RB(x))],.3,SR2,.7) for x in np.arange(0,W,1.9)]; 
        for f,w,co in((lambda x:RT(x)+1.7,.4,SR2),(lambda x:RB(x),1.0,WD2),(lambda x:RT(x)-.1,1.2,P2('#aab6e0','#c4c9d0'))): c.move_to(-9,f(-9)); [c.line_to(x,f(x)) for x in range(-8,W+9,1)]; c.set_line_width(w); c.set_source_rgb(*co); c.stroke()
        for q in range(-9,10): xm=544+q*68; rect(xm+14,RT(xm+14)-6.4,3.6,8,PL); rect(xm+16.4,RT(xm+14)-6.4,1.2,8,PL2); rect(xm+13.3,RT(xm+14)-7.4,5,1.3,SR2)
    def tower(s,X):
        a,b=X0-26,X0+2; t=30; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; rect(l_,t,h_-l_,bt-t,PL); c.rectangle(l_,t,h_-l_,bt-t); fill(lg(l_,0,h_,0,(0,(1,1,1),.2),(.55,(1,1,1),0),(1,(.2,.15,.3),.30)))
        for y in np.arange(t,bt,5.2): [rect(xx,y,3.4 if int(y/5.2)%2 else 2.2,2.9,VB,.85) for xx in(l_,)] ; [rect(h_-(3.4 if int(y/5.2)%2 else 2.2),y,3.4 if int(y/5.2)%2 else 2.2,2.9,VB,.85)]
        dot(m,46,8.6,WD2); dot(m,46,7.6,P2('#fff0c8','#fffdf4')); [line([(m+math.sin(k*math.pi/6)*6.9,46-math.cos(k*math.pi/6)*6.9),(m+math.sin(k*math.pi/6)*5.6,46-math.cos(k*math.pi/6)*5.6)],.7,WD2) for k in range(12)]; line([(m,46),(m,40.8)],.8,WD2); line([(m,46),(m+3.6,47.6)],1,WD2); dot(m,46,.9,RED); (not DAY) and rgl(m,46,17,(1,.88,.55),.5)
        [ (archp(m+d,2.4,59.5,69,0),fill(WD2),archp(m+d,1.7,60.4,69,0),fill(GLW)) for d in(-5.4,5.4)]; rect(l_-1.2,56,h_-l_+2.4,1.3,VB); archp(m,4.6,75,bt); fill(VB); archp(m,3.6,76.2,bt); fill(WD2)
        rect(l_-1.6,t-1,h_-l_+3.2,2.2,WD2); path((l_-2.8,t-.6),(l_+4,t-3,m-6,t-9,m-4.6,t-13),(m+4.6,t-13),(m+6,t-9,h_-4,t-3,h_+2.8,t-.6)); fill(RED); path((m+1,t-13),(m+4.6,t-13),(m+6,t-9,h_-4,t-3,h_+2.8,t-.6),(m+5,t-.6)); fill(RED2,.75)
        rect(m-4,t-18,8,5.2,WD); [ (archp(m+d,1.3,t-17.2,t-13),fill(P2('#ffcf80','#3a2a22'))) for d in(-1.9,1.9)]; dot(m,t-14.6,.9,P2('#ffd68a','#f0b63a')); poly([(m-5.2,t-17.6),(m,t-28.4),(m+5.2,t-17.6)],RED); poly([(m,t-28.4),(m+5.2,t-17.6),(m+1,t-17.6)],RED2); line([(m,t-28),(m,t-30)],.5,P2('#ffd68a','#e2b64a'))
    def front(s,X): band(clubT,lowT,WD); [line([(x,clubT(x)),(x,lowT(x))],.3,WD2,.8) for x in np.arange(0,W,2.1)]; cv(lambda x:clubT(x)+4,1.1,WD3); [dot(x,clubT(x)+1.8+(i%3)*.5,1.15,FL[i%3]) for i,x in enumerate(np.arange(0,W,1.9))]; [dot(x,clubT(x)+3.1,.8,P2('#1f4a38','#3f8a45')) for x in np.arange(0,W,2.1)]; cv(lambda x:ribT(x)-.3,.7,WD3)
    def rim(): band(lambda x:lowT(x)-1.8,lambda x:lowT(x)+.8,WD); cv(lambda x:lowT(x)+.7,.5,WD2); [dot(x,lowT(x)-2.4-(i%3)*.4,1.0,FL[i%3]) for i,x in enumerate(np.arange(0,W,1.8))]; [dot(x,lowT(x)-1.5,.7,P2('#1f4a38','#3f8a45')) for x in np.arange(0,W,1.9)]; cv(lambda x:lowT(x)-.7,.5,WD3)
    stands(arc,tower,front,PL2,rim,bnk=(70,172),bh=15)
elif KIND=='lasvegas':
    if not DAY: c.rectangle(280,2,530,82); fill(lg(0,4,0,80,(0,(.45,.25,.85),0),(1,(1,.42,.40),.66)))
    q=random.Random(5)
    # banded desert mountains to the west
    for lay,(y0,am,cs) in enumerate(((58,15,P2('#3a2a5e','#c9a59a')),(66,9,P2('#2a1f4c','#b8806a')))):
        f=lambda x:y0-am*(.55*math.sin(x*.021+lay*2)+.35*math.sin(x*.053+1.3+lay)+.16*math.sin(x*.13+lay)+.07*math.sin(x*.31)); c.move_to(280,90); [c.line_to(x,f(x)) for x in np.arange(280,811,1.5)]; c.line_to(810,90); c.close_path(); fill(cs)
        region([(280,90)]+[(x,f(x)) for x in np.arange(280,811,1.5)]+[(810,90)]); 
        for k in range(5): c.move_to(280,f(280)+4+k*4.4); [c.line_to(x,f(x)*.72+y0*.28+4+k*4.4) for x in np.arange(280,811,3)]; c.set_line_width(1.5); c.set_source_rgba(*P2(('#4a3570','#33255a')[k%2],('#e0bfa8','#a8705c')[k%2]),.55); c.stroke()
        for _ in range(130): x=q.uniform(282,806); y=f(x)+q.uniform(.5,8); poly([(x,y),(x+q.uniform(1,3),y+q.uniform(4,10)),(x-q.uniform(.4,1.4),y+q.uniform(4,10))],P2('#1f1740','#96604e'),.28)
        c.restore()
    if DAY: c.rectangle(280,50,530,32); fill(lg(0,50,0,80,(0,(1,.92,.82),0),(1,(1,.92,.82),.45)))
    NE=[(1,.35,.62),(.30,.88,1),(1,.80,.30),(.62,.45,1),(.4,1,.6)]
    def hotel(x,w,h,co,kind='',t=0,lt=None,seed=1):
        qq=random.Random(seed); hzc=(.96,.84,.76) if DAY else (.42,.20,.46); a=hz3(co,hzc,t); b=tuple(v*.72 for v in a); y=HZ-h
        if kind=='curve': path((x-w/2,HZ),(x-w/2,y+2),(x-w*.2,y-1.4,x+w*.2,y-1.4,x+w/2,y+2),(x+w/2,HZ)); fill(lg(x-w/2,0,x+w/2,0,(0,b,1),(.4,a,1),(1,b,1)))
        else: rect(x-w/2,y,w*.72,h,a); rect(x+w*.22,y,w*.28,h,b)
        for yy in np.arange(y+3,HZ-1,2.0):
            if DAY: rect(x-w/2+.4,yy,w-.8,.75,hz3(rgb('#5a7890'),hzc,t),.55)
            else: [qq.random()<.62 and rect(xx,yy,1.1,1,qq.choice(LAMP),qq.uniform(.5,1)*(1-t*.6)) for xx in np.arange(x-w/2+.7,x+w/2-1,1.7)]
        if lt and not DAY: line([(x-w/2,y),(x+w/2,y)],.9,lt); rgl(x,y,w*.8,lt,.45)
        if kind=='crown': poly([(x-w/2,y),(x-w*.3,y-4),(x+w*.3,y-4),(x+w/2,y)],a)
        rect(x-w/2,y,.5,h,WHT,.35 if DAY else .15)
    CO=['#e6d2b4','#d9b48c','#c9d3dc','#b98a6a','#e8dcc8','#9fb4c4'] if DAY else ['#3a2a58','#4a2f5c','#2c2f62','#54345a','#33264e','#262a58']
    for k in range(46): x=288+k*11.4+q.uniform(-3,3); hotel(x,q.uniform(8,13),q.uniform(8,22),rgb(q.choice(CO)),q.choice(['','','curve','crown']),.42,None,k)
    # a black glass pyramid with its beam, and golden towers
    def pyramid(x,h,w):
        if not DAY: c.move_to(x-.5,HZ-h); c.line_to(x-2.6,0); c.line_to(x+2.6,0); c.line_to(x+.5,HZ-h); c.close_path(); fill(lg(0,0,0,HZ-h,(0,(.85,.92,1),.0),(1,(.9,.95,1),.55))); rgl(x,HZ-h,9,(.9,.95,1),.9)
        poly([(x-w,HZ),(x,HZ-h),(x+w*.30,HZ)],P2('#23264e','#4a5a6c')); poly([(x+w*.30,HZ),(x,HZ-h),(x+w,HZ)],P2('#0e1030','#26323f')); [ (line([(x-w*u,HZ-h*(1-u)),(x+w*.30*u,HZ-h*(1-u))],.28,P2('#5a62a8','#93a8b8'),.8),line([(x+w*.30*u,HZ-h*(1-u)),(x+w*u,HZ-h*(1-u))],.22,P2('#33386c','#5a6d7c'),.8)) for u in np.arange(.08,1,.075)]; line([(x,HZ-h),(x-w,HZ)],.5,P2('#c9d6ff','#dfeaf0')); line([(x,HZ-h),(x+w*.30,HZ)],.45,P2('#c9d6ff','#dfeaf0'),.8)
        if not DAY: [ (dot(x-w*u,HZ-h*(1-u),.4,WHT),dot(x+w*u,HZ-h*(1-u),.4,WHT)) for u in np.arange(.08,1,.1)]
    hotel(306,16,24,rgb(CO[3]),'crown',.12,NE[2],91); pyramid(346,29,27)
    hotel(385,13,31,rgb('#d8a850') if DAY else rgb('#7a5228'),'curve',.05,NE[2],92); hotel(400,13,36,rgb('#e8bc62') if DAY else rgb('#8a5e2c'),'curve',.0,NE[2],93); hotel(470,15,33,rgb(CO[4]),'crown',.08,NE[0],94); hotel(487,14,27,rgb(CO[2]),'curve',.08,NE[1],95); hotel(571,14,29,rgb(CO[1]),'',.08,None,96); hotel(637,14,24,rgb(CO[0]),'curve',.08,NE[0],97); hotel(706,15,32,rgb('#c98a5a') if DAY else rgb('#70422e'),'curve',.0,NE[2],98); hotel(722,14,28,rgb('#d89a66') if DAY else rgb('#7c4a30'),'curve',.0,NE[2],99); hotel(776,16,21,rgb(CO[2]),'crown',.10,NE[1],100); hotel(793,12,27,rgb(CO[4]),'',.10,None,101)
    # the half-size iron tower
    def iron(x,y,h):
        A_,B_=P2('#ffcf7a','#a87850'),P2('#b87432','#6d482f'); (not DAY) and (rgl(x,y-h*.35,h*.62,(1,.75,.35),.5)); wd=lambda u:h*(.205*(1-u)**2.6+.018+.028*(1-u)); N=60
        for s_ in(-1,1): poly([(x+s_*wd(u),y-h*u) for u in np.linspace(0,1,N)]+[(x+s_*wd(u)*(.52 if u<.34 else .2 if u<.62 else 0),y-h*u) for u in np.linspace(1,0,N)],B_ if s_>0 else A_)
        for u0,u1,n in((.0,.165,3),(.18,.34,4),(.36,.96,16)):
            for k in range(n): a_,b_=u0+(u1-u0)*k/n,u0+(u1-u0)*(k+1)/n; [ (line([(x+s_*wd(a_),y-h*a_),(x+s_*wd(b_)*(.55 if u0<.35 else -1),y-h*b_)],.34,A_),line([(x+s_*wd(a_)*(.55 if u0<.35 else -1),y-h*a_),(x+s_*wd(b_),y-h*b_)],.34,A_)) for s_ in(-1,1)]
        c.move_to(x-wd(0)*.52,y); c.curve_to(x-wd(0)*.42,y-h*.15,x+wd(0)*.42,y-h*.15,x+wd(0)*.52,y); c.set_line_width(.9); c.set_source_rgb(*A_); c.stroke()
        for u,t_ in((.17,1.7),(.35,1.4),(.955,.9)): w=wd(u)*1.16+.5; rect(x-w,y-h*u-t_*.6,2*w,t_,A_); rect(x-w,y-h*u+t_*.25,2*w,.4,B_)
        path((x-1,y-h),(x-1,y-h-1.6,x+1,y-h-1.6,x+1,y-h)); fill(A_); line([(x,y-h-1),(x,y-h-5)],.45,A_); (not DAY) and (dot(x,y-h-1,.8,WHT),rgl(x,y-h-1,8,(1,.95,.8),.9),[dot(x+r.uniform(-1,1)*wd(u),y-h*u,.32,WHT,r.uniform(.5,1)) for u in np.random.default_rng(3).random(60)])
    iron(532,HZ+1,53)
    # the big wheel
    wx,wy,R_=604,57,20.5; WC=P2('#d8e0ff','#ffffff'); (not DAY) and rgl(wx,wy,34,(.95,.35,.75),.42); [line([(wx+d,HZ),(wx,wy)],1.3,P2('#8a80c0','#e6ecf0')) for d in(-11,11)]; [line([(wx,wy),(wx+R_*math.cos(a_),wy+R_*math.sin(a_))],.22,WC,.85) for a_ in np.arange(0,6.28,math.pi/14)]
    for rr,w_,co in((R_,1.5,P2('#ff5a9c','#f4f8fa')),(R_-1.5,.4,WC)): c.arc(wx,wy,rr,0,7); c.set_line_width(w_); c.set_source_rgb(*co); c.stroke()
    for k in range(28): a_=k*math.pi/14; px,py=wx+(R_+1.7)*math.cos(a_),wy+(R_+1.7)*math.sin(a_); dot(px,py,1.25,P2('#b8d8ff','#3f7fae')); dot(px-.3,py-.3,.5,WHT)
    dot(wx,wy,2,WC)
    # the great sphere, showing a sunset
    sx,sy,SR_=670,62.5,17.5; (not DAY) and rgl(sx,sy,SR_*2.0,(1,.55,.35),.5); c.save(); c.arc(sx,sy,SR_,0,7); c.clip(); c.rectangle(sx-SR_,sy-SR_,40,40); fill(lg(0,sy-SR_,0,sy+SR_,*(((0,'#3a1f8c',1),(.35,'#c8388c',1),(.56,'#ff7a4a',1),(.68,'#ffd25a',1),(.70,'#1f3f8c',1),(1,'#0f1f5c',1)) if not DAY else ((0,'#5a6d8c',1),(.4,'#39495f',1),(1,'#1f2a3a',1))))); 
    if not DAY: dot(sx,sy+3.4,5.4,(1,.93,.62)); c.rectangle(sx-SR_,sy+SR_*.40,40,20); fill(lg(0,sy+SR_*.4,0,sy+SR_,(0,'#2a4f9c',1),(1,'#101c50',1))); [rect(sx+r.gauss(0,4.4),sy+7.6+r.random()*9,r.uniform(2,6),.5,(1,.82,.45),.8) for _ in range(26)]; [poly([(sx+d-1,sy+7.4),(sx+d,sy+7.4-h_),(sx+d+1,sy+7.4)],(.10,.06,.24)) for d,h_ in((-13,5),(-11,8),(-9,4),(9,5),(11,9),(13,6))]
    for u in np.arange(-1,1.01,.11): line([(sx-SR_,sy+u*SR_),(sx+SR_,sy+u*SR_)],.16,(0,0,0),.30)
    for u in np.arange(-.95,1,.16): c.move_to(sx,sy-SR_); c.curve_to(sx+u*SR_*1.33,sy-SR_*.8,sx+u*SR_*1.33,sy+SR_*.8,sx,sy+SR_); c.set_line_width(.16); c.set_source_rgba(0,0,0,.3); c.stroke()
    g=C.RadialGradient(sx-6,sy-8,2,sx-2,sy-3,SR_*1.25); g.add_color_stop_rgba(0,1,1,1,.42 if DAY else .16); g.add_color_stop_rgba(.5,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.42); c.set_source(g); c.paint(); c.restore()
    # the tall observation tower at the north end
    x=745; TA,TB,TC=P2('#e0d4f4','#fbf6ee'),P2('#8a78b4','#cdbfae'),P2('#4a3c78','#8f8272'); (not DAY) and rgl(x,22,24,(1,.45,.7),.5)
    path((x-7.4,HZ),(x-3.4,60,x-2.2,48,x-2.1,24),(x-.5,24),(x-.6,48,x-1.6,60,x-4,HZ)); fill(TA); path((x+7.4,HZ),(x+3.4,60,x+2.2,48,x+2.1,24),(x+.5,24),(x+.6,48,x+1.6,60,x+4,HZ)); fill(TC); rect(x-1,24,2,HZ-24,TB)
    poly([(x-2.4,25.6),(x-7.4,19),(x+7.4,19),(x+2.4,25.6)],TB); poly([(x-2.4,25.6),(x-7.4,19),(x-1,19),(x-.6,25.6)],TA); rect(x-8,16.6,16,2.6,TA); rect(x-7.6,17.2,15.2,1.1,P2('#ffd68a','#4a6a86')); rect(x-6.6,13.6,13.2,3,TB); rect(x-6.2,14.2,12.4,1.1,P2('#ffd68a','#4a6a86')); rect(x-5,11.6,10,2,TA); poly([(x-2.6,11.6),(x-1,7),(x+1,7),(x+2.6,11.6)],TB); poly([(x-.8,7),(x+.8,7),(x+.15,.6),(x-.15,.6)],TA); (not DAY) and (line([(x-8,19.2),(x+8,19.2)],.8,NE[0]),dot(x,1.2,.8,(1,.3,.35)),rgl(x,1.4,5,(1,.3,.35),.8))
    # palms, a still lake with its fountains, and the famous sign
    for x in np.arange(292,800,7.2):
        if not 484<x<588: palm(x+r.uniform(-2,2),HZ+4,r.uniform(8,13),r.uniform(-1.4,1.4),.30,False,int(x))
    rect(280,HZ+3.4,530,10,P2('#241a3c','#d8b890')); [rect(x,HZ+2.8+r.random(),r.uniform(5,12),1.6,P2(r.choice(['#3a2a50','#2c2146']),r.choice(['#e8ccaa','#c9a27c']))) for x in range(284,800,9)]
    path((484,HZ+6),(500,HZ+2.4,574,HZ+2.4,590,HZ+6),(596,HZ+12),(478,HZ+12)); fill(lg(0,HZ+2,0,91,(0,P2('#4a3f8c','#5fb8d0'),1),(1,P2('#1c1d58','#2f86b0'),1))); 
    if not DAY: rgl(536,HZ-4,46,(.9,.8,1),.35)
    for k in range(27):
        u=(k-13)/13; x=537+u*43; h=(27-15*abs(u)**1.4)*(.75+.35*math.cos(k*1.9)); y=HZ+5.6; c.move_to(x-.5,y); c.curve_to(x-.7,y-h*.7,x-.3,y-h,x,y-h*1.02); c.curve_to(x+.3,y-h,x+.7,y-h*.7,x+.5,y); c.close_path(); fill(lg(0,y-h,0,y,(0,WHT,.25),(.4,WHT,.85),(1,WHT,.75) if DAY else (1,(1,.9,.7),.9))); [dot(x+r.gauss(0,.8),y-h*r.uniform(.6,1.08),r.uniform(.2,.5),WHT,.7) for _ in range(9)]
    if not DAY: shimmer([(500+k*8,r.choice(LAMP)) for k in range(10)],HZ+6,5)
    def sign(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); PO=P2('#8fa0dc','#5fa0c4'); (not DAY) and rgl(0,-26,38,(1,.72,.45),.6); [rect(d-.9,-22,1.8,22,PO) or rect(d+.2,-22,.7,22,P2('#4a549c','#3d7898')) for d in(-9.6,9.6)]
        out=[(-20,-26),(0,-41.4),(20,-26),(0,-15.6)]; path((-21.6,-26),(-15,-33,-7,-39,0,-41.6),(7,-39,15,-33,21.6,-26),(14,-21,6,-17,0,-15),(-6,-17,-14,-21,-21.6,-26)); fill(P2('#ffd25a','#e8b93a')); path((-19.4,-26),(-13.6,-32.2,-6.4,-37.4,0,-39.8),(6.4,-37.4,13.6,-32.2,19.4,-26),(12.8,-21.8,5.6,-18.2,0,-16.4),(-5.6,-18.2,-12.8,-21.8,-19.4,-26)); fill(P2('#fff8ec','#fffdf6'))
        for k in range(44):   # bulbs round the edge
            u=k/44*4; i=int(u); f_=u-i; P_=[((-20.5,-26),(-14.2,-32.7),(-6.8,-38.3),(0,-40.7)),((0,-40.7),(6.8,-38.3),(14.2,-32.7),(20.5,-26)),((20.5,-26),(13.4,-21.4),(5.8,-17.6),(0,-15.7)),((0,-15.7),(-5.8,-17.6),(-13.4,-21.4),(-20.5,-26))][i]; b_=[(1-f_)**3,3*f_*(1-f_)**2,3*f_*f_*(1-f_),f_**3]; px=sum(w_*p_[0] for w_,p_ in zip(b_,P_)); py=sum(w_*p_[1] for w_,p_ in zip(b_,P_)); dot(px,py,.62,WHT if k%2 or DAY else (1,.93,.6)); (not DAY) and rgl(px,py,2,(1,.85,.4),.6)
        def tx(t,x_,y_,sz,co,face='Poppins',it=0,bold=1): c.select_font_face(face,1 if it else 0,bold); c.set_font_size(sz); e=c.text_extents(t); c.move_to(x_-e[2]/2-e[0],y_); c.show_text(t); fill(co)
        for k,ch in enumerate('WELCOME'): X_=-9.6+k*3.2; Y_=-33.4+.045*(X_*X_)*0+abs(X_)*.0; dot(X_,-32.6,1.75,P2('#e8f0ff','#ffffff')); c.arc(X_,-32.6,1.75,0,7); c.set_line_width(.25); c.set_source_rgb(*rgb('#c8303c')); c.stroke(); tx(ch,X_,-31.5,3.0,rgb('#d8283a'))
        tx('to Fabulous',0,-27.6,4.0,rgb('#2f6fc4'),'Dancing Script',1); tx('LAS VEGAS',0,-21.8,5.6,rgb('#d8283a')); tx('NEVADA',0,-18.7,2.2,rgb('#2f6fc4'))
        cx,cy=0,-46.4; (not DAY) and rgl(cx,cy,11,(1,.5,.3),.8); [poly([(cx+math.sin(a_-.17)*1.4,cy-math.cos(a_-.17)*1.4),(cx+math.sin(a_)*(5.6 if i%2==0 else 3.6),cy-math.cos(a_)*(5.6 if i%2==0 else 3.6)),(cx+math.sin(a_+.17)*1.4,cy-math.cos(a_+.17)*1.4)],P2('#ff5a4a','#d8342f') if i%2==0 else P2('#ffd25a','#f0b63a')) for i,a_ in enumerate(np.arange(0,6.28,math.pi/8))]; dot(cx,cy,1.5,P2('#fff0b0','#ffe28a')); c.restore()
    sign(434,91.4,1.36)
    # casino stands: a sweeping golden canopy edged with running bulbs, tall fins, and a marquee pylon at each end
    G1,G2,G3,G4=P2('#ffe2a0','#fbe3a4'),P2('#d89a4a','#dba94e'),P2('#8a4f34','#a06d2c'),P2('#2a1530','#4f3018'); MG,TL=(1,.32,.60) if not DAY else rgb('#c8385c'),(.25,.85,.95) if not DAY else rgb('#2f8f9c'); IV=P2('#7a5a88','#fff4e0')
    def bulbs(f,st,x0=0,x1=W,R_=.62):
        for i,x in enumerate(np.arange(x0,x1,st)): dot(x,f(x),R_,(1,.96,.80) if not DAY else (1,1,.94)); (not DAY) and i%2==0 and rgl(x,f(x),3,(1,.82,.4),.55)
    wv=lambda x:2.6*math.cos((x-544)*2*math.pi/68); CT=lambda x:ct(x)+2+wv(x)*-1; CB=lambda x:CT(x)+7.2
    def arc(s,X):
        band(CT,upT,P2('#2c1840','#6d3a4c'),1,2)
        for q_ in range(0,20):
            x=X(q_*17+3); y0=CB(x); rect(x-2,y0,4,upT(x)-y0,G2); rect(x-2,y0,1.1,upT(x)-y0,G1); rect(x+1.1,y0,.9,upT(x)-y0,G3); xx=X(q_*17+11.5); yy=upT(xx); path((xx-5.6,yy),(xx-5.6,yy-9),(xx-5.6,yy-13.4,xx+5.6,yy-13.4,xx+5.6,yy-9),(xx+5.6,yy)); fill(lg(0,yy-13,0,yy,(0,P2('#ff9a4a','#8c4a5a'),1),(1,P2('#ffe0a0','#d89a8a'),1))); [line([(xx+d,yy-12),(xx+d,yy)],.45,G3) for d in(-2.8,0,2.8)]; c.move_to(xx-5.6,yy); c.line_to(xx-5.6,yy-9); c.curve_to(xx-5.6,yy-13.4,xx+5.6,yy-13.4,xx+5.6,yy-9); c.line_to(xx+5.6,yy); c.set_line_width(.8); c.set_source_rgb(*G1); c.stroke(); (not DAY) and rgl(xx,yy-6,13,(1,.68,.35),.5)
        band(CT,CB,G2,1,2); band(lambda x:CT(x)+2.2,lambda x:CB(x)-2,IV if DAY else rgb('#4a1f4c'),1,2); 
        for x in np.arange(0,W,17): y=(CT(x+3)+CB(x+3))/2+.1; poly([(x+3+math.sin(k*math.pi/4)*(2 if k%2==0 else .75),y-math.cos(k*math.pi/4)*(2 if k%2==0 else .75)) for k in range(8)],G1 if not DAY else rgb('#d8a03a'))
        cv(lambda x:CT(x)+2.2,.55,MG); cv(lambda x:CB(x)-2,.55,TL); (not DAY) and (cv(lambda x:CT(x)+2.2,3,MG,.16),cv(lambda x:CB(x)-2,3,TL,.16)); bulbs(lambda x:CT(x)+.6,3.4); bulbs(lambda x:CB(x)-.3,3.4); cv(lambda x:CB(x)+.7,.6,G4,.6)
    def tower(s,X):
        a,b=X0-25,X0+1; t=24; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; rect(l_,t+10,h_-l_,bt-t-10,G2); rect(l_,t+10,3,bt-t-10,G1); rect(h_-3,t+10,3,bt-t-10,G3)
        path((l_,t+10),(l_,t-2,m-4,t-6,m,t-10),(m+4,t-6,h_,t-2,h_,t+10)); fill(G2); path((l_+3,t+12),(l_+3,t+2,m-3,t-1,m,t-4),(m+3,t-1,h_-3,t+2,h_-3,t+12),(h_-3,bt),(l_+3,bt)); fill(P2('#3a1746','#7c2f48'))
        for k,(w,co) in enumerate(((8,MG),(5.6,G1),(3.2,TL))): c.move_to(m-w,bt-22); c.line_to(m-w,t+14-k*0); c.curve_to(m-w,t+8+k,m-w*.4,t+5+k*2,m,t+2.4+k*3); c.curve_to(m+w*.4,t+5+k*2,m+w,t+8+k,m+w,t+14); c.line_to(m+w,bt-22); c.set_line_width(1.1); c.set_source_rgb(*co); c.stroke(); (not DAY) and (c.move_to(m-w,bt-22),c.line_to(m-w,t+14),c.move_to(m+w,bt-22),c.line_to(m+w,t+14),c.set_line_width(4),c.set_source_rgba(*co,.18),c.stroke())
        rect(l_+3.6,bt-21,h_-l_-7.2,12,P2('#fff2d0','#fffaf0')); [rect(l_+5.4,bt-19+k*3.4,(h_-l_-10.8)*(1,.72,.86)[k],1.3,(MG,G3,TL)[k],.9) for k in range(3)]; (not DAY) and rgl(m,bt-15,17,(1,.9,.6),.5)
        [ (dot(x,y,.72,(1,.97,.82)),(not DAY) and i%2==0 and rgl(x,y,3.4,(1,.82,.4),.6)) for x in(l_+1.5,h_-1.5) for i,y in enumerate(np.arange(t+3,bt-1,3.5))]
        cy=t-13; (not DAY) and rgl(m,cy,19,(1,.6,.3),.75); [poly([(m+math.sin(a_-.12)*2,cy-math.cos(a_-.12)*2),(m+math.sin(a_)*(9.4 if i%2==0 else 6),cy-math.cos(a_)*(9.4 if i%2==0 else 6)),(m+math.sin(a_+.12)*2,cy-math.cos(a_+.12)*2)],G1 if i%2==0 else MG) for i,a_ in enumerate(np.arange(0,6.28,math.pi/8))]; dot(m,cy,2.6,(1,.97,.85)); palm(X(X0+13),bt,25,3*s,.52,True,4)
    def front(s,X): band(clubT,lowT,IV if DAY else rgb('#4a1f4c')); cv(lambda x:clubT(x)+.6,1.4,G2); cv(lambda x:lowT(x)-.8,1.4,G2); [poly([(x+math.sin(k*math.pi/4)*(2.1 if k%2==0 else .8),clubT(x)+4.6-math.cos(k*math.pi/4)*(2.1 if k%2==0 else .8)) for k in range(8)],G1 if not DAY else rgb('#d8a03a')) for x in np.arange(3,W,8.5)]; bulbs(lambda x:clubT(x)+.6,3.4,R_=.5); cv(lambda x:ribT(x)-.3,.6,G1)
    def rim(): band(lambda x:lowT(x)-2.4,lambda x:lowT(x)+.8,G2); cv(lambda x:lowT(x)-2.4,.6,G1); cv(lambda x:lowT(x)+.9,.4,G4,.7); bulbs(lambda x:lowT(x)-.9,4.25,R_=.7)
    stands(arc,tower,front,P2('#2c1840','#6d3a4c'),rim,bnk=(70,172),bh=12)
elif KIND=='london':
    haze=(.84,.88,.92) if DAY else (.36,.30,.52); q=random.Random(6)
    if not DAY: c.rectangle(280,6,530,78); fill(lg(0,8,0,80,(0,(.38,.38,.85),0),(1,(1,.62,.40),.52)))
    def wins(x,y0,w,y1,dx=1.8,dy=2.4,p=.5,a=1,day='#5f7890'): [ (rect(xx,y,1,1.2,q.choice(LAMP),q.uniform(.5,1)*a) if q.random()<p else None) if not DAY else rect(xx,y,1,1.3,rgb(day),.55*a) for y in np.arange(y0,y1-1,dy) for xx in np.arange(x,x+w-.6,dx)]
    CO=['#c9bda8','#b8a890','#a9b4c0','#d6ccb8','#b08a74','#9aa8b6'] if DAY else ['#22264e','#2c2c56','#1e2450','#343060','#3c2f54','#262c5a']
    for lay,(h0,h1,t) in enumerate(((6,17,.55),(5,13,.28))):
        x=284
        while x<806: w=q.uniform(6,12); h=q.uniform(h0,h1)*(1.35 if 560<x<660 else 1); co=hz3(rgb(q.choice(CO)),haze,t); rect(x,HZ-h,w,h+1,co); rect(x+w*.74,HZ-h,w*.26,h+1,tuple(v*.8 for v in co)); wins(x+.8,HZ-h+1.6,w-1.4,HZ,a=1-t); q.random()<.4 and [rect(x+w*k,HZ-h-1.8,1.2,1.9,tuple(v*.85 for v in co)) for k in(.2,.6)]; x+=w+q.uniform(-.4,.6)
    A1,A2,A3,A4=[rgb(k) for k in (('#f0dcb0','#cfb07c','#96794e','#574530') if DAY else ('#ffd89a','#b8804e','#5f4458','#221c3c'))]; GD=P2('#ffe2a0','#e2b64a'); SL,SL2=P2('#3a4478','#6d7a88'),P2('#222a58','#4c5866'); WS,WS2,WS3=P2('#f0e2d0','#f6f2e8'),P2('#a08ca8','#d2ccc0'),P2('#54486c','#9a958c'); GLW=(1,.86,.55) if not DAY else rgb('#4a4036')
    # the Palace of Westminster and its clock tower
    def pinn(x,y,h,w=1): rect(x-w,y-h*.4,2*w,h*.4,A2); poly([(x-w*1.2,y-h*.4),(x,y-h),(x+w*1.2,y-h*.4)],A3)
    (not DAY) and rgl(352,70,54,(1,.75,.4),.5)
    x0,x1=300,392; rect(x0,HZ-14,x1-x0,16,A2); rect(x0,HZ-14,x1-x0,.8,A1); poly([(x0,HZ-14),(x0+4,HZ-18),(x1-4,HZ-18),(x1,HZ-14)],SL); 
    for x in np.arange(x0+2,x1,3.7): rect(x-.55,HZ-15,1.1,16,A1); rect(x+.55,HZ-15,.4,16,A3,.7); pinn(x,HZ-14.4,4.2,.6)
    for x in np.arange(x0+3.85,x1-2,3.7): [ (archp(x,.95,y,y+4,.5),fill(GLW,.95 if not DAY else .8)) for y in(HZ-12.4,HZ-6.6)]; rect(x-1.2,HZ-7.7,2.4,.5,A1)
    for x,w,h in((304,8,36),(352,4.4,28)):   # the great square tower, and the slim central spire
        if x==304: rect(x-w,HZ-h,2*w,h,A2); rect(x+w*.4,HZ-h,w*.6,h,A3,.55); [ (archp(x+d,1.3,y,y+7.4,.5),fill(GLW,.95 if not DAY else .8)) for d in(-4.6,0,4.6) for y in(HZ-h+3.4,HZ-h+13,HZ-h+23)]; [rect(x-w,y,2*w,.6,A1) for y in(HZ-h+11.6,HZ-h+21.6)]; [ (rect(x+d-1.3,HZ-h-2,2.6,h+2,A1),rect(x+d+.5,HZ-h-2,.8,h+2,A3,.7),poly([(x+d-1.5,HZ-h-2),(x+d,HZ-h-8.4),(x+d+1.5,HZ-h-2)],A3)) for d in(-w,w)]; line([(x,HZ-h),(x,HZ-h-11)],.4,A3); usx=x
        else: poly([(x-4,HZ-17),(x-2.8,HZ-h),(x+2.8,HZ-h),(x+4,HZ-17)],A2); [rect(x+d,HZ-h+1.4,.9,8,GLW) for d in(-1.8,-.4,1)]; poly([(x-3,HZ-h),(x,HZ-h-13),(x+3,HZ-h)],SL); poly([(x,HZ-h-13),(x+3,HZ-h),(x+.6,HZ-h)],SL2)
    def ben(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-33,27,(1,.86,.5),.62); w=4.1; rect(-w,-30,2*w,30,A2); rect(1.6,-30,w-1.6,30,A3,.55); [rect(d-.32,-29.4,.64,29,A1) for d in(-3.6,-2.2,-.75,.75,2.2,3.6)]; [rect(-w,-30+k*4.9,2*w,.55,A1) for k in range(7)]; [rect(d,-28+k*4.9,.7,2.9,GLW,.9 if not DAY else .6) for d in(-1.8,-.35,1.1) for k in range(6)]
        rect(-5,-39.6,10,10,A2); rect(2.6,-39.6,2.4,10,A3,.5); rect(-5.4,-30.2,10.8,1,A1); rect(-5.4,-40.2,10.8,1,A1); dot(0,-34.7,4.15,GD); dot(0,-34.7,3.6,(1,.98,.86) if not DAY else rgb('#fbf8ee')); [line([(math.sin(k*math.pi/6)*3.3,-34.7-math.cos(k*math.pi/6)*3.3),(math.sin(k*math.pi/6)*2.7,-34.7-math.cos(k*math.pi/6)*2.7)],.32,rgb('#2a2a3c')) for k in range(12)]; line([(0,-34.7),(0,-37.5)],.45,rgb('#1c1c2c')); line([(0,-34.7),(-1.8,-33.7)],.55,rgb('#1c1c2c')); (not DAY) and rgl(0,-34.7,8,(1,.95,.7),.6)
        poly([(-5.2,-40.2),(-3.2,-45),(3.2,-45),(5.2,-40.2)],SL); poly([(1.6,-40.2),(1,-45),(3.2,-45),(5.2,-40.2)],SL2); rect(-3,-49,6,4,A2); [rect(d-.4,-48.5,.8,3.3,GLW if not DAY else A4) for d in(-2,-.7,.7,2)]; rect(-3.4,-49.4,6.8,.7,GD); poly([(-3.2,-49.4),(0,-59),(3.2,-49.4)],SL); poly([(0,-59),(3.2,-49.4),(.7,-49.4)],SL2); line([(0,-58.8),(0,-61.4)],.4,GD); [poly([(d-.7,-40),(d,-44.4),(d+.7,-40)],A1) for d in(-4.8,4.8)]; c.restore()
    ben(403,HZ+1.4,1.06)
    # the wheel on the riverbank
    wx,wy,R_=464,53.4,23.6; WC=P2('#cfe0ff','#ffffff'); (not DAY) and rgl(wx,wy,40,(.40,.55,1),.45); [line([(wx+d,HZ+1),(wx+1,wy)],1.25,P2('#7f90d0','#eef2f5')) for d in(-13,3)]; [line([(wx,wy),(wx+R_*math.cos(a_),wy+R_*math.sin(a_))],.2,WC,.8) for a_ in np.arange(0,6.28,math.pi/16)]
    for rr,w_,co in((R_,1.0,P2('#8fb0ff','#ffffff')),(R_-1.8,.4,WC)): c.arc(wx,wy,rr,0,7); c.set_line_width(w_); c.set_source_rgb(*co); c.stroke()
    for k in range(32): a_=k*math.pi/16; b_=a_+math.pi/32; line([(wx+R_*math.cos(a_),wy+R_*math.sin(a_)),(wx+(R_-1.8)*math.cos(b_),wy+(R_-1.8)*math.sin(b_))],.2,WC); px,py=wx+(R_+1.6)*math.cos(a_),wy+(R_+1.6)*math.sin(a_); oval(px,py,1.6,1.05,P2('#a8c4ff','#8fb4cc')); oval(px-.3,py-.3,.8,.4,WHT)
    dot(wx,wy,1.7,WC)
    # St Paul's
    def paul(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s); (not DAY) and rgl(0,-18,30,(1,.86,.62),.55); rect(-20,-10.6,40,10.6,WS2); rect(-20,-10.6,40,.7,WS); [rect(d,-9,1,3.4,WS3) or rect(d,-4.4,1,3.4,WS3) for d in np.arange(-18.6,19,2.5)]; rect(-20,-5.4,40,.6,WS)
        for d in(-15.6,15.6): rect(d-2.4,-17,4.8,7,WS2); rect(d-2.4,-17,1.4,7,WS); rect(d-1,-15.8,2,4,WS3); path((d-2.4,-17),(d-2.2,-20,d-.8,-21,d,-23.4),(d+.8,-21,d+2.2,-20,d+2.4,-17)); fill(WS2); dot(d,-23.6,.5,GD)
        rect(-6.6,-16,13.2,5.6,WS2); poly([(-7.4,-10.8),(7.4,-10.8),(0,-14)],WS) if 0 else None; rect(-8.4,-13,16.8,2.6,WS2); rect(-8.4,-13,16.8,.6,WS); rect(-7.8,-20.6,15.6,7.8,WS3); [shaft(-7.6*math.cos(u),.46,-20.4,-13,WS,WS2,WS3) for u in np.linspace(0,math.pi,13)]; rect(-8.4,-21.6,16.8,1.2,WS); rect(-6.8,-24,13.6,2.6,WS2)
        path((-6.8,-23.8),(-6.8,-29.6,-3.4,-33,0,-33.4),(3.4,-33,6.8,-29.6,6.8,-23.8)); fill(lg(-7,0,7,0,(0,P2('#7a88c8','#9fb0b8'),1),(.35,P2('#b8c4ee','#cddadd'),1),(1,P2('#3f4a88','#6d808c'),1))); [ (c.move_to(u*6.7,-24),c.curve_to(u*6.7,-29.4,u*3.6,-32.6,u*1,-33.2),c.set_line_width(.3),c.set_source_rgba(*WS3,.6),c.stroke()) for u in(-.75,-.4,0,.4,.75)]; rect(-1.5,-37,3,3.8,WS); rect(-.6,-36.4,1.2,2.6,WS3); path((-1.5,-37),(-1.3,-38.8,1.3,-38.8,1.5,-37)); fill(WS2); dot(0,-39.4,.7,GD); line([(0,-39.8),(0,-42.4)],.45,GD); line([(-.9,-41.4),(.9,-41.4)],.4,GD); c.restore()
    paul(527,HZ+.6,.96)
    # the glass shard, the curved tower, the leaning wedge and the pickle-shaped one
    SG,SG2,SG3=P2('#7f98e0','#cfe6f0'),P2('#4058a4','#93b8cc'),P2('#232f6c','#5a86a2')
    x=577; (not DAY) and rgl(x,14,18,(.8,.9,1),.6); poly([(x-9.6,HZ),(x-1.2,6.4),(x+.6,3.4),(x+2,HZ)],SG); poly([(x+2,HZ),(x+.6,3.4),(x+1.7,7),(x+9.6,HZ)],SG2); poly([(x-5,HZ),(x-1.2,8),(x+.2,8),(x-1.6,HZ)],SG2,.7); [line([(x-9.6+(y_-HZ)/(3.4-HZ)*10,y_),(x+9.6-(y_-HZ)/(3.4-HZ)*9,y_)],.2,WHT,.4 if DAY else .16) for y_ in np.arange(12,HZ,2)]; (not DAY) and [q.random()<.5 and rect(x+u*9*(y_-3)/(HZ-3),y_,.95,1,q.choice(LAMP),q.uniform(.5,1)) for y_ in np.arange(20,HZ-1,2) for u in np.arange(-.85,.8,.22)]
    path((598,HZ),(597.4,56,595.8,48,595,41.4),(597,39,608,39,610,41.4),(609.2,48,607.4,56,606.8,HZ)); fill(SG2); [line([(596.4+k*2.6,40.4),(599.2+k*1.6,HZ)],.35,SG,.8) for k in range(6)]; wins(598.6,44,8,HZ,p=.5,a=.8)
    poly([(613,HZ),(613,HZ),(622,30),(624,30),(624,HZ)],SG); poly([(620,HZ),(622.6,30),(624,30),(624,HZ)],SG3); [line([(613+(HZ-y_)*9/(HZ-30),y_),(624,y_)],.25,SG2,.8) for y_ in np.arange(33,HZ,2.4)]; wins(618,44,5,HZ,p=.4,a=.8)
    x=639; c.save(); path((x-5.4,HZ),(x-8.6,68,x-8.6,54,x-6,46),(x-4.4,40.6,x-1.6,36.4,x,36),(x+1.6,36.4,x+4.4,40.6,x+6,46),(x+8.6,54,x+8.6,68,x+5.4,HZ)); c.set_source(lg(x-8,0,x+8,0,(0,SG2,1),(.3,SG,1),(.65,SG2,1),(1,SG3,1))); c.fill_preserve(); c.clip(); [line([(x-22+k*4.6,HZ),(x-6+k*4.6,34)],1.1,P2('#1d2658','#3f6680'),.75) for k in range(9)]; [line([(x+22-k*4.6,HZ),(x+6-k*4.6,34)],.3,SG,.9) for k in range(9)]; [line([(x-9,y_),(x+9,y_)],.2,WHT,.4) for y_ in np.arange(38,HZ,2.4)]; c.restore(); (not DAY) and [q.random()<.45 and rect(x+u,y_,.95,1,q.choice(LAMP),.85) for y_ in np.arange(48,HZ-1,2.4) for u in np.arange(-6,6,1.8)]
    # trees on the embankment, then the Thames
    for x in np.arange(284,806,3.1): dot(x+r.uniform(-1,1),HZ-.2+r.uniform(-.6,.4),r.uniform(1.3,2.2),P2(r.choice(['#10302c','#16382f','#0e2a2a']),r.choice(['#4a7a42','#5a8a4a','#3f6d3c'])))
    rect(280,HZ+.6,530,1.4,WS2); rect(280,HZ+.6,530,.4,WS); [rect(x,HZ+.9,.5,1.1,WS3,.6) for x in range(284,806,6)]
    water(HZ+2,92,((0,'#262a5e','#7f9cae'),(.5,'#181d4a','#5f8398'),(1,'#101436','#8aa8b4')),n=560,g=(('#4a549c','#0c1236','#6a6cb0'),('#d6e6ea','#44687c','#ffffff','#5a8094')))
    if not DAY: shimmer([(x_,co) for x_,co in [(403,(1,.9,.6)),(400,(1,.9,.6)),(406,(1,.9,.6)),(464,(.6,.75,1)),(450,(.6,.75,1)),(478,(.6,.75,1)),(527,(1,.88,.65)),(520,(1,.88,.65)),(534,(1,.88,.65)),(577,(.85,.9,1)),(690,(1,.88,.6)),(746,(1,.88,.6))]*2+[(r.uniform(300,790),r.choice(LAMP)) for _ in range(44)]],HZ+3)
    def bus(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); R1_,R2_=P2('#d8343c','#d8262c'),P2('#8a1f30','#a01a20'); path((-7,-1),(-7,-7.6),(-6.9,-8.8,-6,-9.2,-5,-9.2),(6,-9.2),(6.8,-9.2,7,-8.6,7,-7.6),(7,-1)); fill(R1_); rect(-7,-1.8,14,.9,R2_); [rect(-6.2+k*2.1,-8.1,1.6,1.8,(1,.90,.62) if not DAY else rgb('#3a4a5c')) for k in range(6)]; [rect(-6.2+k*2.1,-4.7,1.6,2,(1,.90,.62) if not DAY else rgb('#3a4a5c')) for k in range(5)]; rect(-7,-5.6,14,.45,WS); [dot(d,-.8,1.15,rgb('#15151f')) or dot(d,-.8,.5,WS2) for d in(-4.4,4.4)]; c.restore()
    # Tower Bridge, close to us
    ST,ST2,ST3=[rgb(k) for k in (('#f0e6cc','#c8b894','#8a7a5c') if DAY else ('#ffe0b0','#a8845e','#4a3a54'))]; BB,BB2=P2('#5f9af0','#5aa0cc'),P2('#33559c','#33709c'); T1,T2=694,748; dy=82.2
    (not DAY) and [rgl(x,58,30,(1,.80,.48),.5) for x in(T1,T2)]
    def cab(x): 
        if x<T1: return dy-1.4-27*max(0,(x-(T1-44))/44)**1.8
        return dy-1.4-27*max(0,((T2+44)-x)/44)**1.8
    for sgn,T_ in((-1,T1),(1,T2)):
        for d in np.arange(9,44,3.2): x=T_+sgn*d; line([(x,cab(x)),(x,dy)],.35,BB)
        for o_ in(0,1.8): c.move_to(T_+sgn*7,cab(T_+sgn*7)+o_); [c.line_to(T_+sgn*d,cab(T_+sgn*d)+o_*(1-d/60)) for d in np.arange(7,44.1,1)]; c.set_line_width(.9 if not o_ else .5); c.set_source_rgb(*BB); c.stroke()
        x=T_+sgn*46; rect(x-3.6,dy-15,7.2,22,ST2); rect(x-3.6,dy-15,2,22,ST); archp(x,2,dy-8,dy,.4); fill(ST3); poly([(x-4.4,dy-15),(x,dy-20.6),(x+4.4,dy-15)],SL)
    rect(642,dy,162,2.2,BB); rect(642,dy,162,.5,WS); rect(642,dy+2,162,.6,BB2); [line([(x,dy+2.1),(x+1.5,dy+.5),(x+3,dy+2.1)],.25,WS,.9) for x in np.arange(642,803,3)]
    for y_ in(47.6,51.4): rect(T1,y_,T2-T1,1.5,BB); rect(T1,y_,T2-T1,.4,WS)
    [line([(T1+6+k*3.5,49.2),(T1+9.5+k*3.5,51.4)],.35,WS) or line([(T1+9.5+k*3.5,49.2),(T1+6+k*3.5,51.4)],.35,WS) for k in range(12)]
    for x in(T1,T2):
        rect(x-9.4,dy+2,18.8,8,ST2); rect(x-9.4,dy+2,18.8,.8,ST); rect(x+3,dy+2,6.4,8,ST3,.5); rect(x-7,38,14,dy-38,ST2); rect(x+2.6,38,4.4,dy-38,ST3,.45); rect(x-7,38,1,dy-38,ST)
        for y_ in(46,54.4,64.6): rect(x-7.6,y_,15.2,1,ST); rect(x-7.6,y_+1,15.2,.4,ST3,.6)
        [ (archp(x+d,1.2,y_,y_+5.6,.5),fill(GLW if not DAY else rgb('#4c5866'))) for d in(-3.6,0,3.6) for y_ in(40,48,56.6)]; archp(x,4.6,68,dy,.5); fill(ST); archp(x,3.6,69.4,dy,.5); fill(P2('#ffb860','#5a6470'))
        for d in(-7,7): rect(x+d-1.7,35,3.4,dy-35,ST); rect(x+d+.4,35,1.3,dy-35,ST3,.6); [rect(x+d-1.9,y_,3.8,.6,ST2) for y_ in(46,54.4,64.6)]; poly([(x+d-2,35),(x+d,25.6),(x+d+2,35)],SL); poly([(x+d,25.6),(x+d+2,35),(x+d+.4,35)],SL2); line([(x+d,26),(x+d,23.6)],.3,GD)
        poly([(x-5.4,38),(x-2.4,24),(x+2.4,24),(x+5.4,38)],SL); poly([(x+1.4,38),(x+.8,24),(x+2.4,24),(x+5.4,38)],SL2); rect(x-2,31,4,4.6,ST); rect(x-1,32,2,3,GLW if not DAY else ST3); poly([(x-2.4,31),(x,28.4),(x+2.4,31)],SL2); rect(x-2.6,23,5.2,1.2,GD); poly([(x-1.2,23),(x,16.8),(x+1.2,23)],SL2); line([(x,17),(x,14.4)],.4,GD)
    bus(664,dy,.62); bus(676,dy,.62); bus(722,dy,.66); bus(781,dy,.6)
    def boat(x,y,s,m=1): c.save(); c.translate(x,y); c.scale(s*m,s); poly([(-14,-2.6),(15,-3.2),(12,.6),(-12,.6)],P2('#5a64a8','#f4f6f6')); rect(-14,-1.2,27,.7,P2('#d8343c','#c83038')); rect(-10,-5.8,18,3.1,P2('#8a94d0','#ffffff')); [rect(-9.2+k*2.2,-5,1.5,1.6,(1,.88,.58) if not DAY else rgb('#3a5268')) for k in range(8)]; rect(3,-8.4,5,2.7,P2('#8a94d0','#ffffff')); rect(3.6,-7.8,3.8,1.2,(1,.88,.58) if not DAY else rgb('#3a5268')); line([(-8,-5.8),(-8,-9)],.3,WS3); c.restore()
    boat(500,88.8,.78); boat(598,87.6,.56,-1); boat(436,87,.46)
    # a Victorian station of a stand: brick piers, painted iron and great fans of glass, with a turreted tower
    BR,BR2,BR3,CM,CM2=P2('#9a5048','#b5553f'),P2('#5f2c38','#86382b'),P2('#34182a','#5a241c'),P2('#ffdcae','#f4e6c8'),P2('#a07a78','#cdb890'); IR,IR2=P2('#3f8a86','#2f7f6a'),P2('#1f4a58','#1d5648'); GLA=P2('#ffcf84','#c4dfe6')
    def glfan(x,y,w,h):   # a glazed arch with iron spokes
        path((x-w,y),(x-w,y-h*1.33,x+w,y-h*1.33,x+w,y)); fill(lg(0,y-h,0,y,(0,P2('#b8743c','#93bccb'),1),(1,GLA,1))); [line([(x,y),(x+math.sin(a_)*w*1.0,y-math.cos(a_)*h*1.0)],.45,IR) for a_ in np.linspace(-1.35,1.35,9)]
        for k,wd in((1,1.7),(.66,.6),(.34,.6)): c.move_to(x-w*k,y); c.curve_to(x-w*k,y-h*1.33*k,x+w*k,y-h*1.33*k,x+w*k,y); c.set_line_width(wd); c.set_source_rgb(*IR); c.stroke()
        c.move_to(x-w,y); c.curve_to(x-w,y-h*1.33,x+w,y-h*1.33,x+w,y); c.set_line_width(.5); c.set_source_rgb(*P2('#8fd8cc','#8fd0b8')); c.stroke()
    BT=lambda x:ct(x)+12
    def arc(s,X):
        band(BT,upT,BR,1,4); bricks(-4,W+4,.8,16,BR3,1.6,4,.38,BT)
        for q_ in range(0,20):
            x=X(q_*17+11.5); t=BT(x)+3.4; b=upT(x)-.4; archp(x,4.7,t-1,b,.0); fill(CM); archp(x,3.6,t,b,.0); fill(lg(0,t,0,b,(0,P2('#c0703a','#3a4a5a'),1),(1,GLA,1))); line([(x,t),(x,b)],.5,IR2); line([(x-3.6,(t+b)/2+1),(x+3.6,(t+b)/2+1)],.45,IR2); (not DAY) and rgl(x,b-5,11,(1,.75,.4),.45); xx=X(q_*17+3); rect(xx-1.5,BT(xx),3,upT(xx)-BT(xx),CM2); rect(xx-1.5,BT(xx),.8,upT(xx)-BT(xx),CM)
        for q_ in range(-17,18):
            x=544+q_*34; y=BT(x)+.4; glfan(x,y,16.4,13.4); (not DAY) and rgl(x,y-6,17,(1,.75,.4),.32)
        for q_ in range(-17,17): x=544+q_*34+17; y=BT(x); rect(x-1.5,y-10.6,3,11,IR); rect(x-1.5,y-10.6,.9,11,P2('#8fd8cc','#8fd0b8')); dot(x,y-11.6,1.5,CM); poly([(x-1,y-12.6),(x,y-16),(x+1,y-12.6)],GD); [ (c.arc(x+d,y-7.4,1.6,0,7),c.set_line_width(.5),c.set_source_rgb(*IR2),c.stroke()) for d in(-3,3)]
        cv(lambda x:BT(x)+.6,2.0,CM); cv(lambda x:BT(x)+1.8,.5,BR3,.8); [rect(x,BT(x)+1.8,1.1,1,CM2) for x in np.arange(0,W,2.4)]
    def tower(s,X):
        a,b=X0-28,X0+2; t=32; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; rect(l_,t,h_-l_,bt-t,BR); bricks(l_,h_,t,bt,BR3,1.7,4.2,.4); c.rectangle(l_,t,h_-l_,bt-t); fill(lg(l_,0,h_,0,(0,(1,.95,.85),.18),(.5,(1,1,1),0),(1,(0,0,0),.26)))
        [rect(l_-.8,y,h_-l_+1.6,1.7,CM) or rect(l_-.8,y+1.7,h_-l_+1.6,.4,BR3,.6) for y in(t+1,50,68)]
        [ (archp(m+d,2.7,y,y+hh,.45),fill(CM),archp(m+d,1.9,y+1,y+hh,.45),fill(P2('#ffc868','#46566a')),line([(m+d,y+1),(m+d,y+hh)],.4,CM),(not DAY) and rgl(m+d,y+6,8,(1,.75,.4),.4)) for d in(-7.4,0,7.4) for y,hh in((36.4,11.6),(54.6,11.6))]; archp(m,6,73,bt,.4); fill(CM); archp(m,4.8,74.4,bt,.4); fill(P2('#d88a48','#46566a'))
        poly([(l_+1,t+1),(m-6,t-18),(m+6,t-18),(h_-1,t+1)],SL); poly([(m+4,t+1),(m+2.6,t-18),(m+6,t-18),(h_-1,t+1)],SL2); [line([(l_+1+(m-6-l_-1)*u,t+1-19*u),(h_-1-(h_-1-m-6)*u,t+1-19*u)],.25,SL2,.8) for u in np.arange(.1,1,.12)]; rect(m-6.6,t-19,13.2,1.4,GD); [poly([(m+d-.5,t-19),(m+d,t-21.6),(m+d+.5,t-19)],GD) for d in(-5.4,-2.7,0,2.7,5.4)]
        rect(m-3.4,t-9,6.8,8,CM); archp(m,1.9,t-7.6,t-1,.4); fill(P2('#ffc868','#46566a')); poly([(m-4.2,t-9),(m,t-14),(m+4.2,t-9)],SL2)
        for x in(l_+.4,h_-.4): rect(x-2.6,t-5,5.2,bt-t+5,BR); rect(x-2.6,t-5,1.3,bt-t+5,CM2,.7); rect(x+1.4,t-5,1.2,bt-t+5,BR3,.5); [rect(x-3,y,6,1.7,CM) for y in(t-5,t+1,50,68)]; poly([(x-3.4,t-5),(x,t-18),(x+3.4,t-5)],SL); poly([(x,t-18),(x+3.4,t-5),(x+.8,t-5)],SL2); line([(x,t-17.6),(x,t-20.4)],.4,GD)
    def front(s,X): band(clubT,lowT,BR); bricks(-4,W+4,.8,10,BR3,1.7,4.2,.4,clubT); cv(lambda x:clubT(x)+.5,1.1,CM); cv(lambda x:lowT(x)-1,1.1,CM); cv(lambda x:ribT(x)-.3,.6,GD); [ (c.arc(x,clubT(x)+4.7,1.9,0,7),fill(CM),c.arc(x,clubT(x)+4.7,1.2,0,7),fill(IR)) for x in np.arange(3,W,8.5)]
    def rim(): band(lambda x:lowT(x)-1.8,lambda x:lowT(x)+.8,CM); cv(lambda x:lowT(x)+.9,.4,BR3,.7); [ (line([(x,lowT(x)-1.8),(x,lowT(x)-5)],.55,IR),poly([(x-.55,lowT(x)-5),(x,lowT(x)-6.4),(x+.55,lowT(x)-5)],GD)) for x in np.arange(X0+34,W-X0-32,3.4)]; region([(X0+32,0),(W-X0-32,0),(W-X0-32,140),(X0+32,140)]); cv(lambda x:lowT(x)-4.4,.55,IR); c.restore()
    stands(arc,tower,front,BR2,rim,bnk=(70,172),bh=13,u0=12)
