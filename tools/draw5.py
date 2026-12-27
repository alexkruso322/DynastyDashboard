# Draws Great Wall, Washington, Atlantis, Lunar Bowl, Yosemite, Dubai, Swiss Alps, Las Vegas and London with the same pieces as the others.
# usage: python3 draw5.py <folder> <night|day> <kind>. The mountain views come from terrain5/sculpt.py. Original artwork.
import sys,os,textwrap
HERE=os.path.dirname(os.path.abspath(__file__)); s3=open(HERE+'/draw3.py').read()
W5={'greatwall':('#1c1a28','#7d6c58','#e0a060','#f4e6c8'),'washington':('#141c38','#8c94a4','#ffe2b0','#ffffff'),'atlantis':('#06243c','#2f7f8c','#7ff0dc','#eafff6'),'lunar':('#10131f','#5b606c','#ffb45a','#ffffff'),'yosemite':('#17171f','#5f5347','#e0a660','#f0dfc0'),'dubai':('#1a1a2c','#a08a66','#ffd58a','#fff6e2'),'swissalps':('#1a1420','#7a3a30','#ffcf8a','#ffffff'),'lasvegas':('#1a0e2a','#6d3a4a','#ffd25a','#fff0c0'),'london':('#1a1620','#6d3a34','#ffd9a0','#f6ead2')}
exec(s3[s3.index('src=open'):s3.index("if KIND in('island'")].replace("}[KIND]",","+",".join(f"'{k}':{v}" for k,v in W5.items())+"}[KIND]",1))
PKH=lambda n,d:d if DAY else n
J0=j
exec(textwrap.dedent(s3[s3.index('    def palm('):s3.index('    FAR=[')]))
def cv(f,w,col,a=1,x0=-9,x1=W+9,st=2): c.move_to(x0,f(x0)); [c.line_to(x,f(x)) for x in np.arange(x0+st,x1+st/2,st)]; c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
def dot(x,y,r_,col,a=1): c.arc(x,y,r_,0,7); c.set_source_rgba(*col,a); c.fill()
def path(*p):   # p: points, or 6-tuples for curves
    c.move_to(*p[0]); [c.curve_to(*q) if len(q)==6 else c.line_to(*q) for q in p[1:]]; c.close_path()
def fill(col,a=1): c.set_source(col) if isinstance(col,C.Pattern) else c.set_source_rgba(*col,a); c.fill()
def oval(x,y,rx,ry,col,a=1): c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); fill(col,a)
P2=lambda n,d:rgb(d if DAY else n)
LAMP=[(1,.84,.5),(1,.93,.74),(1,.72,.42)]; WHT=(1,1,1)
hz3=lambda k,f,t:tuple(v+(g-v)*t for v,g in zip(k,f))
sys.setrecursionlimit(5000)
ct,upT,ribT,clubT,lowT=lv(25,13),lv(51,38),lv(80,66),lv(84,71),lv(91,80); X0=286; HZ=79
def archp(x,w,y0,y1,pt=0):   # an arched opening; pt makes the top pointed
    c.move_to(x-w,y1); c.line_to(x-w,y0+w*(1+pt)); 
    if pt: c.curve_to(x-w,y0+w*.45,x-w*.45,y0+w*.25,x,y0); c.curve_to(x+w*.45,y0+w*.25,x+w,y0+w*.45,x+w,y0+w*(1+pt))
    else: c.arc(x,y0+w,w,math.pi,0)
    c.line_to(x+w,y1); c.close_path()
def shaft(x,w,y0,y1,A,B,D): c.rectangle(x-w,y0,2*w,y1-y0); fill(lg(x-w,0,x+w,0,(0,B,1),(.32,A,1),(.66,B,1),(1,D,1)))
def bricks(x0,x1,y0,y1,col,h=2.2,w=5,a=.5,f=None):
    k=0; y=y0
    while y<y1:
        if f: [line([(x,f(x)+y),(x+w,f(x+w)+y)],.22,col,a) for x in np.arange(x0,x1,w)]; [line([(x+(w/2 if k%2 else 0),f(x)+y),(x+(w/2 if k%2 else 0),f(x)+min(y+h,y1))],.2,col,a*.8) for x in np.arange(x0,x1,w)]
        else: line([(x0,y),(x1,y)],.22,col,a); [line([(x,y),(x,min(y+h,y1))],.2,col,a*.8) for x in np.arange(x0+(w/2 if k%2 else 0),x1,w)]
        y+=h; k+=1
def stands(arc,tower,front,under,rim,seats=(12,2.45),lit=((1.04,.78),(1.05,.62)),sh=((0,.42),(.3,.1),(1,0)),bnk=(70,172),bh=7,cut=0,u0=4):
    for s,X in sides:
        region([(X(-20),-8),(X(X0-cut),-8),(X(X0-cut),lowT(X0)+1),(X(-20),140)]); band(lambda x:ct(x)+u0,upT,under,1,4); arc(s,X)
        deck(ribT,upT,*seats,*(lit[0] if DAY else lit[1]),3 if s>0 else 4); tunnels(ribT,upT,.2,.46,0,2.6); shade(upT,ribT,sh); band(ribT,clubT,P2('#100e18','#26262c')); front(s,X); c.restore(); tower(s,X)
    deck(wall,lowT,11,2.75,*((1.08,.80) if DAY else (1.18,.66)),5); tunnels(wall,lowT,.42,.68,0,3.0); rim()
    for x in(*bnk,*[W-b for b in bnk]): bank(x,ct(x)-bh,6,2,pole=ct(x))
def tpoly(X,pts,col,a=1): poly([(X(x),y) for x,y in pts],col,a)   # the same shape on both sides
def tw_box(X,a,b,t,bt): l_,h_=sorted((X(a),X(b))); return l_,h_
def land(kind): pic(HERE+f'/terrain5/{kind}-{"day" if DAY else "night"}.png',284,0,520)
def water(y0,y1,cols,x0=280,x1=810,n=620,seed=3,g=(('#3b4f8c','#0a1230','#5a6fb0'),('#bfe6f7','#1f6fa8','#ffffff','#2a7fb8'))):
    r=random.Random(seed); gr=C.LinearGradient(0,y0,0,y1); [gr.add_color_stop_rgb(t,*PK(nn,d)) for t,nn,d in cols]; c.rectangle(x0,y0,x1-x0,y1-y0); fill(gr)
    for _ in range(n): u=r.random(); y=y0+.8+u*(y1-y0-1); rect(r.uniform(x0,x1),y,r.uniform(1.4,5)*(1+u),.28+.2*u,rgb(r.choice(g[1] if DAY else g[0])),r.uniform(.25,.7))
def shimmer(L,y0,n=9,seed=5):   # lights running down into the water
    r=random.Random(seed)
    for x,co in L: [rect(x-1.1+r.uniform(-.8,.8),y0+k*1.05,r.uniform(1.2,2.8),.45,co,(.85-.08*k)*r.uniform(.5,1)) for k in range(n)]
def leafy(x,y,s,cols,r,n=9):
    for _ in range(n): dot(x+r.gauss(0,s*.7),y-abs(r.gauss(0,s*.6)),s*r.uniform(.35,.6),rgb(r.choice(cols)))
def flag(x,y,h,w,draw,pole=None): line([(x,y),(x,y-h)],.5,pole or P2('#c9d3e4','#f3f6fa')); c.save(); c.translate(x,y-h); draw(w); c.restore()
def birds(L,col): [ (c.move_to(x-2.2*s,y-.9*s),c.curve_to(x-1.2*s,y-1.5*s,x-.4*s,y-.8*s,x,y),c.curve_to(x+.4*s,y-.8*s,x+1.2*s,y-1.5*s,x+2.2*s,y-.9*s),c.set_line_width(.42*s),c.set_source_rgb(*col),c.stroke()) for x,y,s in L]
r=random.Random(17)

if KIND=='greatwall':
    if not DAY: c.rectangle(270,10,550,80); fill(lg(0,12,0,70,(0,(.3,.35,.8),0),(1,(1,.55,.30),.30)))
    land(KIND)
    if DAY: birds([(470,13,1),(478,16.4,.8),(486,12.4,.7),(676,20,.7),(683,18,.8)],rgb('#4a5a66'))
    B1,B2,B3,B4=[rgb(k) for k in (('#e8d9b8','#c6b08a','#94805f','#5a4a36') if DAY else ('#c99a72','#6d5553','#40364a','#1f1a2c'))]; RD,RD2,GD,TL,TL2=[P2(n,d) for n,d in(('#c9342c','#c8362c'),('#7a1f24','#8a2420'),('#ffc860','#f0b63a'),('#28415f','#3f6f6a'),('#1a2c48','#2b504e'))]
    per=lambda x:ct(x)+3.6
    def lantern(x,y,s=1):
        if not DAY: rgl(x,y+2.4*s,9*s,(1,.42,.18),.75)
        line([(x,y-1.4*s),(x,y)],.3,GD); oval(x,y+2.2*s,2.05*s,2.0*s,RD if DAY else (1,.36,.20)); oval(x-.4*s,y+2*s,.9*s,1.7*s,(1,.55,.42) if DAY else (1,.72,.40),.6); rect(x-1.1*s,y-.1*s,2.2*s,.55*s,GD); rect(x-1.1*s,y+3.9*s,2.2*s,.55*s,GD); line([(x,y+4.4*s),(x,y+6.2*s)],.45*s,GD)
    def arc(s,X):   # a rampart: arched windows in grey brick under a battlement
        band(per,lambda x:upT(x)-.2,B2,1,4); bricks(-6,W+6,1,26,B4,2.1,5.2,.42,per)
        for q in range(0,33):
            x=X(q*17*.5*2+8.5) if 0 else X(q*17+3)
            if not -10<x<W+10: continue
            t=per(x)+6.2; b=upT(x)-3.4; archp(x,3.9,t-1.1,b+.4); fill(B1); archp(x,2.9,t,b); fill(lg(0,t,0,b,(0,P2('#5a2a1c','#2a221c'),1),(1,P2('#ffb04e','#5d4a36'),1))); rect(x-3.9,b,7.8,.9,B1); (not DAY) and rgl(x,b-3,9,(1,.62,.25),.5); line([(x+3.9,t+2.4),(x+3.9,b)],.5,B4,.5)
        band(lambda x:per(x)-.2,lambda x:per(x)+1.4,B1,1,4); cv(lambda x:per(x)+1.8,.6,B4,.7); 
        for x in np.arange(-4,W+8,6.8): y=per(x+2)-.1; rect(x,y-4.4,4.2,4.6,B2); rect(x,y-4.4,4.2,.8,B1); rect(x+3.5,y-4.4,.7,4.5,B3); rect(x+1.6,y-2.7,1,1.5,B4)
        cv(lambda x:upT(x)-2.3,.9,B3); [lantern(X(q*17+11.5),per(X(q*17+11.5))+3.6,.92) for q in range(0,17)]
    def tower(s,X):   # a watchtower at the open end, with a swept tile roof
        a,b=X0-31,X0+5; t=20; bt=lowT(X0)+2; P=[(a+2.4,t),(b-2.4,t),(b+1,bt),(a-1,bt)]; tpoly(X,P,B2); region([(X(x),y) for x,y in P]); l_,h_=tw_box(X,a-1,b+1,0,0); bricks(l_,h_,t,bt,B4,2.3,5.6,.45); c.rectangle(l_,0,h_-l_,140); fill(lg(l_,0,h_,0,(0,(1,.96,.85),.28),(.5,(1,1,1),0),(1,(0,0,0),.30)))
        if not DAY: c.rectangle(l_,t,h_-l_,80); fill(lg(0,t,0,bt,(0,(.04,.03,.12),.3),(1,(1,.6,.25),.30)))
        c.restore()
        for yy,h in((33,10),(56,11)):
            for d in(-8.6,0,8.6): x=X((a+b)/2)+d; archp(x,3.2,yy-1.2,yy+h+.4); fill(B1); archp(x,2.3,yy,yy+h); fill(lg(0,yy,0,yy+h,(0,P2('#7a3a1c','#2a221c'),1),(1,P2('#ffc062','#5d4a36'),1))); (not DAY) and rgl(x,yy+h-3,9,(1,.62,.25),.45)
        rect(l_-1,t+7.4,h_-l_+2,1.2,B1); rect(l_-1,t+8.6,h_-l_+2,.6,B4,.6); rect(l_-1,50.4,h_-l_+2,1.1,B1); rect(l_-1,51.5,h_-l_+2,.5,B4,.6)
        for k in range(5): x=l_+.6+k*(h_-l_-1.2-4.6)/4; rect(x,t-4.4,4.6,4.8,B2); rect(x,t-4.4,4.6,.8,B1); rect(x+3.9,t-4.4,.7,4.4,B3)
        m=(l_+h_)/2; rect(m-11,t-9.6,22,6.6,RD2); [rect(m-10.4+k*4.2,t-9.6,1.1,6.6,RD) for k in range(6)]; [rect(m-8.6+k*4.2,t-8.4,2.2,4,P2('#ffc874','#3a2a22')) for k in range(5)]
        path((m-19,t-10),(m-15,t-10.6,m-11,t-12.6,m-8.6,t-16.2),(m+8.6,t-16.2),(m+11,t-12.6,m+15,t-10.6,m+19,t-10),(m+17.4,t-8.8),(m-17.4,t-8.8)); fill(TL); [line([(m+k*1.05,t-16),(m+k*2.05,t-9.4)],.32,TL2,.9) for k in range(-8,9)]; line([(m-9,t-16.4),(m+9,t-16.4)],1.3,TL2); line([(m-9,t-16.9),(m+9,t-16.9)],.4,GD); line([(m-19,t-10),(m-17.4,t-8.9),(m+17.4,t-8.9),(m+19,t-10)],.8,GD); [dot(m+d,t-17.2,.9,GD) for d in(-9,9)]
        [lantern(m+d,t-7.6,.8) for d in(-15.6,15.6)]
    def front(s,X): band(clubT,lowT,B2); bricks(-6,W+6,.6,10,B4,2.4,5.6,.5,clubT); cv(lambda x:clubT(x)+.3,1,B1); cv(lambda x:ribT(x)-.3,.6,B1); [ (rect(x,clubT(x)+2.2,8.4,3.6,RD2),rect(x+.5,clubT(x)+2.6,7.4,.5,GD),rect(x+.5,clubT(x)+5,7.4,.5,GD)) for x in range(8,W,34)]
    def rim(): 
        band(lambda x:lowT(x)-1.4,lambda x:lowT(x)+1,B2); cv(lambda x:lowT(x)-1.4,.7,B1)
        for x in np.arange(-2,W+4,6.4): y=lowT(x+2); rect(x,y-4.3,4,3.2,B2); rect(x,y-4.3,4,.7,B1); rect(x+3.4,y-4.3,.6,3,B3)
        for x in range(X0+44,W-X0-40,34): lantern(x-1.2,lowT(x)-1.2,.62)
    stands(arc,tower,front,P2('#1c1722','#4a4034'),rim)
elif KIND=='washington':
    M1,M2,M3,M4=[rgb(k) for k in (('#ffffff','#e4e2dc','#b4b3b4','#6f7480') if DAY else ('#fff0d2','#cdb496','#76688a','#2f3052'))]; BL,RE=P2('#2c448c','#2f4f9c'),P2('#a8303c','#c23a42')
    if not DAY: c.rectangle(280,8,530,75); fill(lg(0,10,0,80,(0,(.35,.40,.9),0),(1,(1,.60,.50),.42)))
    # the low city far behind the trees
    for x in np.arange(284,806,5.2): h=r.uniform(3,7.6); w=r.uniform(4,7); rect(x,HZ-4.4-h,w,h+4,P2(r.choice(['#1a2550','#202c5c','#26346a']),r.choice(['#c3cbd6','#cdd2d8','#b7c1cf','#d6d3ce']))); [r.random()<.35 and rect(x+.7+k*1.5,HZ-3.6-h+j*1.9,.8,.9,r.choice(LAMP),.75) for k in range(3) for j in range(2)] if not DAY else [rect(x+.6,HZ-3.7-h+j*1.7,w-1.2,.5,rgb('#93a1b4'),.6) for j in range(3)]
    TR=P2('#0c2a2c','#2f6b3c'),P2('#113432','#3f7f46'),P2('#17403a','#57974e'); 
    def treeline(y,s,x0,x1,st,cols=None):
        for x in np.arange(x0,x1,st): dot(x+r.uniform(-1,1),y+r.uniform(-.7,.7),r.uniform(.8,1.25)*s,r.choice(cols or TR))
    treeline(HZ-3.6,2.8,284,806,2.6)
    def dome_glow(x,y,R,a=.5): (not DAY) and rgl(x,y,R,(1,.86,.62),a)
    # the Capitol on its hill
    def capitol(x,y,k):
        dome_glow(x,y-18*k,42*k,.5); c.save(); c.translate(x,y); c.scale(k,k)
        path((-66,3),(-50,-2,-40,-3,-30,-3),(30,-3),(40,-3,50,-2,66,3)); fill(P2('#12352f','#5c9a50'))
        for a_,b_,h in((-52,-32,13),(-30,-15,11),(-15,15,13.6),(15,30,11),(32,52,13)):
            rect(a_,-3-h,b_-a_,h,M2); rect(a_,-3-h,b_-a_,.7,M1); rect(a_,-3-h-1.1,b_-a_,1.1,M2); rect(a_,-3-h-1.1,b_-a_,.35,M1); rect(b_-.9,-3-h,.9,h,M3,.7); rect(a_,-5.6,b_-a_,2.6,M3,.55); rect(a_,-5.6,b_-a_,.4,M1,.7)
            for q in np.arange(a_+1.2,b_-1.4,2.1): rect(q+.2,-1.6-h,.95,h-5,P2('#2b2a4a','#7d8799'),.9); rect(q-.55,-1.8-h,.6,h-4.2,M1)
        [line([(d,-3),(d,-14.4)],1.3,M3) for d in(-31,31)]
        for d in(-42,0,42): w=8.4 if d else 10; hh=16.4 if d else 17; poly([(d-w,-hh),(d+w,-hh),(d,-hh-3.6)],M2); line([(d-w,-hh),(d,-hh-3.6),(d+w,-hh)],.5,M1); poly([(d-w*.72,-hh-.5),(d+w*.72,-hh-.5),(d,-hh-2.7)],M3,.6)
        poly([(-9,-3),(9,-3),(13,2),(-13,2)],M2); [line([(-9-4*u,-3+5*u),(9+4*u,-3+5*u)],.28,M4,.5) for u in(.2,.4,.6,.8)]
        rect(-10.4,-20.6,20.8,4.2,M2); rect(-10.4,-20.6,20.8,.6,M1); rect(-10.8,-28,21.6,1,M1)   # drum
        rect(-9.4,-27.6,18.8,7.2,P2('#4a4468','#98a0ae')); [shaft(-9.6*math.cos(u),.42,-27.4,-20.6,M1,M2,M3) for u in np.linspace(.0,math.pi,15)]
        rect(-9.2,-31.4,18.4,3.6,M2); [rect(-8.2*math.cos(u)-.45,-30.7,.9,2.2,P2('#ffdf9c','#7d8799')) for u in np.linspace(.12,math.pi-.12,9)]; rect(-9.6,-31.9,19.2,.8,M1)
        path((-8.8,-31.8),(-8.8,-38,-5.4,-42.6,-2.2,-43.6),(2.2,-43.6),(5.4,-42.6,8.8,-38,8.8,-31.8)); fill(lg(-9,0,9,0,(0,M2,1),(.3,M1,1),(.65,M2,1),(1,M3,1)))
        for u in(-.82,-.5,-.17,.17,.5,.82): c.move_to(u*8.6,-32); c.curve_to(u*8.6,-37.6,u*5.4,-42,u*2.3,-43.4); c.set_line_width(.36); c.set_source_rgba(*M4,.55); c.stroke()
        rect(-2.6,-44.4,5.2,1,M1); rect(-1.7,-48.4,3.4,4,P2('#ffe6b4','#aeb4bf')); [rect(d,-48.4,.5,4,M1) for d in(-1.8,-.6,.6,1.5)]; path((-2,-48.4),(-1.8,-50.4,-.6,-51,0,-51.2),(.6,-51,1.8,-50.4,2,-48.4)); fill(M2); poly([(-.65,-51),(.65,-51),(.35,-54.6),(-.35,-54.6)],P2('#8fae9c','#5f7f70')); dot(0,-55,.55,P2('#8fae9c','#5f7f70')); c.restore()
    capitol(619,HZ-1.6,1.26)
    # the Monument, seen past the Lincoln Memorial
    x=509; dome_glow(x,44,40,.45); poly([(x-3.5,HZ-2),(x-2.35,14.8),(x+2.35,14.8),(x+3.5,HZ-2)],M1); poly([(x+1.0,HZ-2),(x+.7,14.8),(x+2.35,14.8),(x+3.5,HZ-2)],M3,.85); poly([(x-2.35,14.8),(x,9.8),(x+.7,14.8)],M1); poly([(x,9.8),(x+2.35,14.8),(x+.7,14.8)],M3); f=(HZ-2-14.8)*.27; poly([(x-3.5,HZ-2),(x-3.2,HZ-2-f),(x+3.2,HZ-2-f),(x+3.5,HZ-2)],M4,.14); [line([(x-2.6-(y-14)/70,y),(x+2.6+(y-14)/70,y)],.16,M4,.3) for y in np.arange(17,76,2.4)]
    if not DAY: [ (dot(x+d,13.6,.4,(1,.25,.25)),rgl(x+d,13.6,2.6,(1,.25,.25),.7)) for d in(-.8,.8)]
    for d in np.linspace(-13,13,14): line([(x+d,HZ-2.6+abs(d)*.03),(x+d,HZ-7)],.22,M1); rect(x+d+.1,HZ-7,1.9,1.1,RE); rect(x+d+.1,HZ-7,.8,.6,BL)
    treeline(HZ-1.4,2.3,284,806,2.7)
    # the Lincoln Memorial, close to the river
    def lincoln(x,y,k):
        dome_glow(x,y-8*k,32*k,.55); c.save(); c.translate(x,y); c.scale(k,k); [rect(-24-d*1.6,-3+d*1.1,48+d*3.2,1.2,M2) or rect(-24-d*1.6,-3+d*1.1,48+d*3.2,.35,M1) for d in range(3)]
        rect(-20.5,-15.4,41,12.4,P2('#e2a860','#8a90a0')); rect(-20.5,-15.4,41,2.4,(0,0,0),.25); [shaft(-20+q*40/11,.95,-15.2,-3,M1,M2,M3) or rect(-21.2+q*40/11,-15.6,2.4,.7,M1) for q in range(12)]
        rect(-22,-19,44,3.6,M2); rect(-22.6,-19.4,45.2,.8,M1); [dot(-20+q*40/11,-17.2,.55,M3) for q in range(12)]; rect(-18,-23.6,36,4.4,M2); rect(-18.5,-24.2,37,.8,M1); rect(-18,-20.2,36,.8,M3,.6); [line([(d,-23),(d+2.4,-21.4)],.3,M3) for d in np.arange(-17,15,3.6)]; rect(-2.4,-13,4.8,10,P2('#fff0c8','#5d6678')); path((-1.7,-3),(-1.9,-7),(-1.1,-8.8),(1.1,-8.8),(1.9,-7),(1.7,-3)); fill(M2); dot(0,-9.6,.9,M2); c.restore()
    lincoln(418,HZ+.4,1.30)
    # the Jefferson Memorial by the water, further south
    def jefferson(x,y,k):
        dome_glow(x,y-9*k,26*k,.55); c.save(); c.translate(x,y); c.scale(k,k); [rect(-17-d*1.4,-2.4+d,34+d*2.8,1.1,M2) or rect(-17-d*1.4,-2.4+d,34+d*2.8,.3,M1) for d in range(3)]
        rect(-14.6,-12.4,29.2,10,P2('#d9a466','#8a90a0')); [shaft(-14.8*math.cos(u),.72,-12.4,-2.4,M1,M2,M3) for u in np.linspace(0,math.pi,14)]; rect(-15.6,-14.6,31.2,2.4,M2); rect(-16,-15,32,.7,M1)
        path((-12.6,-15),(-12,-21,-6,-24.4,0,-24.6),(6,-24.4,12,-21,12.6,-15)); fill(lg(-12,0,12,0,(0,M2,1),(.35,M1,1),(1,M3,1))); [line([(-12.4+q*.5,-15-q*1.5),(12.4-q*.5,-15-q*1.5)],.25,M3,.7) for q in range(1,4)]
        rect(-6.6,-13,13.2,10.6,P2('#e2b070','#9aa0ae')); [shaft(-5.8+q*11.6/5,.62,-12.6,-2.4,M1,M2,M3) for q in range(6)]; rect(-7.2,-14.8,14.4,2,M1); poly([(-7.6,-14.8),(7.6,-14.8),(0,-18.8)],M2); line([(-7.6,-14.8),(0,-18.8),(7.6,-14.8)],.5,M1); c.restore()
    jefferson(746,HZ+1.2,1.26)
    PINK=[rgb(k) for k in(('#f7c3d3','#f2a9c0','#fde0e8','#eb92ae','#fff0f4') if DAY else ('#a8709c','#8c5688','#c890b4','#6d3f74','#dba8c4'))]
    def cherry(x,y,s,seed):
        q=random.Random(seed); line([(x,y),(x-.2*s,y-3*s),(x-1.8*s,y-5.6*s)],.62*s,P2('#22162a','#5a3f3a')); line([(x-.2*s,y-2.6*s),(x+1.8*s,y-5.4*s)],.45*s,P2('#22162a','#5a3f3a'))
        for k in range(58): a=q.uniform(0,6.3); d=q.random()**.6; px,py=x+math.cos(a)*d*4.4*s,y-6.2*s+math.sin(a)*d*2.9*s; dot(px,py,s*q.uniform(.55,1.15),PINK[3] if py>y-5.2*s and q.random()<.6 else PINK[q.choice([0,0,1,2])]); 
        for k in range(16): a=q.uniform(-2.8,-.6); d=q.random()**.5; dot(x+math.cos(a)*d*4*s-.6*s,y-6.6*s+math.sin(a)*d*2.6*s,s*q.uniform(.3,.55),PINK[4 if k%2 else 2])
    # the river, Memorial Bridge and small craft
    water(HZ+1.8,92,((0,'#1f2c60','#6fa9cf'),(.5,'#152048','#4f90bd'),(1,'#0d1636','#7dbbd8')))
    rect(280,HZ+1.4,530,1.1,P2('#6d6a86','#e2dccd')); 
    if not DAY: shimmer([(x_,(1,.90,.70)) for x_ in(396,404,412,418,424,432,440,508,509,510,586,600,612,619,626,640,652,730,738,746,754,762)*2],HZ+3)
    else: [rect(418+r.gauss(0,18),HZ+3+r.random()*7,r.uniform(2,6),.4,WHT,.5) for _ in range(46)]; [rect(509+r.gauss(0,2),HZ+3+r.random()*9,r.uniform(1.4,4),.45,WHT,.6) for _ in range(26)]; [rect(619+r.gauss(0,24),HZ+3+r.random()*6,r.uniform(2,5),.38,WHT,.4) for _ in range(30)]
    by=84.2
    for k in range(4):
        x=300+k*21; path((x-10.5,by),(x-10.5,by+6.8),(x-8.8,by+6.8),(x-8,by+2.4,x+8,by+2.4,x+8.8,by+6.8),(x+10.5,by+6.8),(x+10.5,by)); fill(M2); c.move_to(x-8.8,by+6.6); c.curve_to(x-8,by+2.2,x+8,by+2.2,x+8.8,by+6.6); c.set_line_width(.5); c.set_source_rgb(*M1); c.stroke(); rect(x+9,by+.6,3,6,M3,.8); dot(x+10.5,by+3.6,1.1,M1)
    rect(284,by-1.6,94,1.9,M2); rect(284,by-1.6,94,.5,M1); [rect(x_,by-1.1,.5,1,M4,.5) for x_ in np.arange(285,378,1.8)]; poly([(378,by-1.6),(388,HZ+1.6),(395,HZ+1.6),(382,by+1.4)],M2)
    for x_ in range(288,378,12): line([(x_,by-1.4),(x_,by-4.8)],.4,M4); dot(x_,by-5.2,.7,(1,.93,.72)); (not DAY) and rgl(x_,by-5.2,4.4,(1,.85,.5),.7)
    for k,(x_,s_) in enumerate(((462,1.05),(473,1.15),(485,.95),(496,.9),(523,.9),(533,1.05),(544,.95),(555,1.1),(684,.95),(694,1.1),(705,1.0),(716,1.15),(781,1.15),(792,1.2),(570,.8),(672,.8),(376,.9),(366,1.0),(354,.85))): cherry(x_,HZ+2.4,s_,k)
    def scull(x,y,s): line([(x-11*s,y),(x+11*s,y)],.7*s,P2('#d8c0a0','#f4efe4')); [ (dot(x+d*s,y-1.9*s,.55*s,rgb('#c9977a')),rect(x+d*s-.6*s,y-1.5*s,1.2*s,1.5*s,RE),line([(x+d*s,y-.8*s),(x+(d+2.6)*s,y+1.2*s)],.25*s,M1)) for d in(-6,-3,0,3)]
    scull(486,87.6,1); scull(586,86,.7)
    def sail(x,y,s,m=1): c.save(); c.translate(x,y); c.scale(s*m,s); poly([(-5,0),(5,0),(6.4,-1.6),(-5.6,-1.6)],P2('#8794c4','#ffffff')); line([(-.4,-1.6),(-.4,-15)],.4,P2('#6d7bb0','#7a838e')); path((-1,-2.2),(-1.4,-8,-1,-12,-.7,-14.6),(-3.6,-9,-5,-5,-5.8,-2.4)); fill(P2('#8f9cc8','#e9edf2')); path((0,-2.2),(0,-14.6),(3,-10.6,5.6,-6,6.4,-2.4)); fill(P2('#c9d3f0','#ffffff')); c.restore()
    sail(664,88.6,.66); sail(722,87.4,.5,-1); sail(456,88.8,.5); sail(540,88.8,.56,-1)
    # white marble stands: tall windows under small pediments, bunting along the front, and a domed pavilion at the open end
    ARC=lambda x:ct(x)+3
    def arc(s,X):
        band(ARC,upT,M2,1,4); cv(lambda x:upT(x)-1,1.4,M1)
        for q in range(0,20):
            x=X(q*17+3); t=ARC(x)+4.6; b=upT(x)-3.6; rect(x-3.6,t+1,7.2,b-t-1,M1); rect(x-2.7,t+2,5.4,b-t-2,P2('#ffd890','#5a6d8c')); rect(x-2.7,t+2,5.4,2,(0,0,0),.22); line([(x,t+2),(x,b)],.4,M1); line([(x-2.7,(t+b)/2+1),(x+2.7,(t+b)/2+1)],.4,M1); (not DAY) and rgl(x,(t+b)/2,9,(1,.82,.5),.35)
            if q%2: poly([(x-5,t+1.2),(x+5,t+1.2),(x,t-2)],M1); poly([(x-3.2,t+.6),(x+3.2,t+.6),(x,t-1.1)],M3,.7)
            else: path((x-5,t+1.2),(x-4.4,t-2,x+4.4,t-2,x+5,t+1.2)); fill(M1); path((x-3.2,t+.7),(x-2.8,t-1.2,x+2.8,t-1.2,x+3.2,t+.7)); fill(M3,.7)
            rect(x-4.4,b,8.8,1,M1); xx=X(q*17+11.5); shaft(xx,1.5,ARC(xx)+3.4,upT(xx)-1.6,M1,M2,M3); rect(xx-2.3,ARC(xx)+2.6,4.6,1.1,M1); rect(xx-2.2,upT(xx)-2.4,4.4,1,M1)
        band(lambda x:ARC(x)-.6,lambda x:ARC(x)+2.8,M2,1,4); cv(lambda x:ARC(x)-.8,1.2,M1); cv(lambda x:ARC(x)+3,.5,M4,.55); [rect(x,ARC(x)+1,1,1,M3) for x in np.arange(-2,W,2.4)]
        for x in np.arange(-2,W+4,2.3): rect(x,ARC(x)-5,1,4,M2); rect(x,ARC(x)-5,.35,4,M1)
        cv(lambda x:ARC(x)-5.4,1.1,M1); [rect(X(q*34+3)-1.7,ARC(X(q*34+3))-6.4,3.4,5.8,M2) or rect(X(q*34+3)-2.1,ARC(X(q*34+3))-6.8,4.2,.9,M1) for q in range(10)]
    def star(x,y,R,col,a=1): poly([(x+math.sin(k*math.pi/5)*(R if k%2==0 else R*.42),y-math.cos(k*math.pi/5)*(R if k%2==0 else R*.42)) for k in range(10)],col,a)
    def tower(s,X):
        a,b=X0-31,X0+5; t=23; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; rect(l_,t,h_-l_,bt-t,M2); c.rectangle(l_,t,h_-l_,bt-t); fill(lg(l_,0,h_,0,(0,(1,1,1),.35),(.5,(1,1,1),0),(1,(0,0,0),.18)))
        [line([(l_,y),(h_,y)],.22,M4,.35) for y in np.arange(t+44,bt,3)]; rect(l_-1.6,62,h_-l_+3.2,1.6,M1); rect(l_-1.6,63.6,h_-l_+3.2,.7,M4,.45)
        rect(l_+3,t+5,h_-l_-6,34,P2('#b07c4a','#7f8da4')); [shaft(l_+4.6+k*(h_-l_-9.2)/3,1.7,t+5,61.6,M1,M2,M3) or rect(l_+2+k*(h_-l_-9.2)/3,t+4.2,5.2,1.3,M1) or rect(l_+2.2+k*(h_-l_-9.2)/3,60.4,4.8,1.6,M1) for k in range(4)]; (not DAY) and rgl(m,50,17,(1,.8,.5),.5)
        rect(l_-1,t-.4,h_-l_+2,4.6,M2); rect(l_-2,t-1.2,h_-l_+4,1.3,M1); rect(l_-1,t+4,h_-l_+2,.6,M4,.5); [star(l_+5+k*(h_-l_-10)/4,t+2.2,1.3,BL) for k in range(5)]
        rect(m-12,t-4.6,24,3.6,M2); rect(m-12.4,t-5,24.8,.9,M1); path((m-10.6,t-4.8),(m-10,t-11,m-5,t-14.4,m,t-14.6),(m+5,t-14.4,m+10,t-11,m+10.6,t-4.8)); fill(lg(m-11,0,m+11,0,(0,M2,1),(.32,M1,1),(1,M3,1)))
        for u in(-.7,-.25,.25,.7): c.move_to(m+u*10.4,t-5); c.curve_to(m+u*10,t-10,m+u*5,t-13.6,m+u*1.4,t-14.5); c.set_line_width(.35); c.set_source_rgba(*M4,.45); c.stroke()
        rect(m-1.5,t-17,3,2.6,M1); dot(m,t-17.4,1,P2('#ffd890','#e2b64a')); archp(m,6.4,70,bt); fill(M1); archp(m,5,71.4,bt); fill(P2('#e09a4c','#55627a'))
    def bunt(x,y,w,h):
        for k,(R_,co) in enumerate(((1,RE),(.70,M1),(.42,BL))): path((x-w*R_,y),(x-w*R_,y+h*R_*1.25,x+w*R_,y+h*R_*1.25,x+w*R_,y)); fill(co)
        [line([(x,y),(x+math.sin(u)*w*.98,y+math.cos(u)*h*.9)],.22,(0,0,0),.2) for u in(-1.1,-.6,-.2,.2,.6,1.1)]
    def front(s,X): band(clubT,lowT,M2); cv(lambda x:clubT(x)+.3,1,M1); cv(lambda x:ribT(x)-.3,.7,M1); [bunt(x,clubT(x)+1.1,7.9,5.4) for x in np.arange(8.5,W,17)]; [star(x,clubT(x)+4.6,1.5,P2('#e0b04a','#e2b64a')) for x in range(0,W,17)]
    def rim(): band(lambda x:lowT(x)-2.8,lambda x:lowT(x)+.7,M2); cv(lambda x:lowT(x)-2.8,.8,M1); cv(lambda x:lowT(x)+.8,.4,M4,.6); [star(x,lowT(x)-1,1,BL if i%2 else RE) for i,x in enumerate(np.arange(4,W,8.5))]
    stands(arc,tower,front,P2('#2a2844','#8a919e'),rim,bnk=(70,172),bh=13)
    for x in(26,121,223,W-26,W-121,W-223):
        y=ct(x)-3.6; line([(x,y),(x,y-12)],.55,M1); w=9; [rect(x+.3,y-12+k*.86,w,.88,RE if k%2==0 else M1) for k in range(7)]; rect(x+.3,y-12,3.8,3.4,BL); [dot(x+1+k*1.1,y-11.2+j*1.1,.24,M1) for k in range(3) for j in range(3)]
elif KIND=='atlantis':
    def sea(t): return [tuple(v/255 for v in q) for q in ()]
    g=C.LinearGradient(0,0,0,96); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in((0,'#123a72','#8fe9e2'),(.18,'#0e2f66','#4cc4d0'),(.50,'#0b2454','#1f8fb0'),(.80,'#0a1c44','#13698f'),(1,'#081534','#0f5478'))]; c.rectangle(-5,-5,W+10,110); fill(g)
    # the surface far above, and light falling through it
    for k in range(260): x=r.uniform(-10,W); y=abs(r.gauss(0,5)); w=r.uniform(6,26); path((x,y),(x+w*.3,y-1.1,x+w*.7,y-1.1,x+w,y),(x+w*.7,y+.7,x+w*.3,y+.7,x,y)); fill(WHT if DAY else rgb('#5f9be0'),r.uniform(.05,.26)*(1-y/16) if y<16 else 0)
    for k in range(15):
        x=290+k*37+r.uniform(-12,12); w=r.uniform(7,18); dx=(x-544)*.42; g=C.LinearGradient(0,0,0,88); al=.17 if DAY else .10; g.add_color_stop_rgba(0,*((.92,1,.94) if DAY else (.55,.80,1)),al); g.add_color_stop_rgba(1,*((.8,1,.95) if DAY else (.45,.7,1)),0)
        for u in(1,.66,.34): poly([(x-w*.5*u,-2),(x+w*.5*u,-2),(x+dx+w*u,90),(x+dx-w*u,90)],(0,0,0),0); path((x-w*.5*u,-2),(x+w*.5*u,-2),(x+dx+w*u,90),(x+dx-w*u,90)); fill(g)
    FZ=PK('#123a6c','#5fc0cc')
    A1,A2,A3,A4=[rgb(k) for k in (('#f2f7e6','#b9d8cc','#6fa6ac','#2f6478') if DAY else ('#a8e8e4','#4f8fa8','#28557c','#12294e'))]; GO,GO2=P2('#ffdc8a','#f3cf72'),P2('#b0844a','#c49a42'); GL=(.55,1,.88) if not DAY else (.86,1,.95)
    q4=lambda t:[hz3(k,FZ,t) for k in(A1,A2,A3,A4)]
    def lit(x,y,R,a=.6,col=None): (not DAY) and rgl(x,y,R,col or (.35,1,.85),a)
    # far rows of drowned towers, fading into the blue
    for lay,(t,n,h0,h1,yb) in enumerate(((.80,30,16,38,80),(.58,22,10,28,83))):
        p1,p2,p3,p4=q4(t)
        for k in range(n):
            x=288+k*(516/n)+r.uniform(-5,5); m=abs(x-544)/256; h=r.uniform(h0,h1)*(1-.45*m); w=r.uniform(4,8.5); rect(x-w/2,yb-h,w,h+8,p2); rect(x+w*.12,yb-h,w*.38,h+8,p3); kd=r.randrange(4)
            if kd==0: path((x-w*.6,yb-h),(x-w*.55,yb-h-w*.8,x+w*.55,yb-h-w*.8,x+w*.6,yb-h)); fill(p2); line([(x,yb-h-w*.6),(x,yb-h-w*1.4)],.5,p2)
            elif kd==1: poly([(x-w*.6,yb-h),(x,yb-h-w*1.7),(x+w*.6,yb-h)],p2); poly([(x+w*.1,yb-h),(x,yb-h-w*1.7),(x+w*.6,yb-h)],p3)
            elif kd==2: rect(x-w*.34,yb-h-5,w*.68,5,p2); path((x-w*.4,yb-h-5),(x-w*.36,yb-h-5-w*.6,x+w*.36,yb-h-5-w*.6,x+w*.4,yb-h-5)); fill(p2)
            for y in np.arange(yb-h+2.4,yb-2,3.6): (r.random()<(.6 if not DAY else .5)) and rect(x-w*.24,y,w*.3,1.4,(GL if not DAY else p4),.75 if not DAY else .4)
        c.rectangle(280,8,530,90); fill(lg(0,16,0,90,(0,FZ,0),(1,FZ,(.38,.30)[lay])))
    # a whale and its calf, gliding high above the city
    def whale(x,y,s,m=1,t=.30):
        a,b,d=[hz3(P2(n_,d_),FZ,t) for n_,d_ in(('#2c5c94','#3f7fa4'),('#17386c','#24587e'),('#6fa8d0','#d8f0ec'))]; c.save(); c.translate(x,y); c.scale(s*m,s)
        path((-26,1.6),(-24,-5.4,-10,-7.6,4,-5.4),(14,-3.8,20,-1.6,27,-2.6),(30,-3.2,33,-6.4,36.4,-7),(35.6,-3.8,33,-1.6,31,-.8),(33.6,.2,35.6,2.4,35.6,5),(32,4.2,29.6,1.4,26,.8),(18,2.2,8,7.4,-6,7.4),(-17,7.4,-25.4,5.4,-26,1.6)); fill(a)
        path((-26,1.8),(-20,3,-10,2.6,0,3.8),(6,4.4,12,3.6,18,2.4),(10,6,2,7.4,-6,7.4),(-17,7.4,-25.4,5.4,-26,1.8)); fill(d); [c.move_to(-24+k*.8,2.6+k*.75) or c.curve_to(-16,3.6+k*.8,-8,4+k*.8,0,4.2+k*.7) or c.set_line_width(.25) or c.set_source_rgba(*b,.7) or c.stroke() for k in range(5)]
        path((-8,4.4),(-6,8,-3,12,2.4,13.6),(2.6,10,0,6.4,-2.4,4.2)); fill(b); path((12,-4.2),(14,-6.6,16.6,-7.4,18,-7.2),(17.4,-5.4,18,-3.8,19,-2.9)); fill(b); dot(-19.6,1.2,.55,b); c.restore()
    whale(388,21,.92,1); whale(436,32,.42,1,.42)
    # the citadel: terraces, a colonnade and a gilded dome with a trident on top
    p1,p2,p3,p4=q4(.10)
    def cyl(x,w,y0,y1): shaft(x,w,y0,y1,p1,p2,p4); rect(x-w*1.5,y0-1,w*3,1.1,p1); rect(x-w*1.4,y1-.9,w*2.8,1,p1)
    X_=556; lit(X_,44,66,.42)
    for k,(w,y,h) in enumerate(((74,78,12),(60,72,7),(47,66.5,6))):
        rect(X_-w,y,2*w,h,p2); rect(X_+w*.35,y,w*.65,h,p3,.5); rect(X_-w,y,2*w,.8,p1); rect(X_-w,y+.8,2*w,.6,p4,.5)
        for x in np.arange(X_-w+3,X_+w-2,5.4): (abs(x-X_)>11) and (archp(x,1.5,y+2,y+h-.2),fill(GL if not DAY else p4,.9 if not DAY else .55)); 
    for w,y in((9,66.5),(10.6,70.6),(12.2,74.6),(13.8,78.6),(15.4,82.6)): rect(X_-w,y,2*w,4,p1,.95); [rect(X_-w,y+j*1.3,2*w,.35,p3,.8) for j in range(3)]
    rect(X_-42,49.6,84,17,p3); rect(X_-42,49.6,84,4,p4,.5); [cyl(X_-40+k*80/14,1.55,50.4,66.6) for k in range(15)]; rect(X_-44,45.8,88,4.4,p2); rect(X_-45,45,90,1.2,p1); [dot(X_-41+k*4.1,48,.85,GO) for k in range(21)]; rect(X_-44,50,88,.6,p4,.6)
    poly([(X_-15,45),(X_+15,45),(X_,37.4)],p2); line([(X_-15.6,45),(X_,37),(X_+15.6,45)],.9,p1); oval(X_,42.4,3,1.7,GO)
    rect(X_-23,34.6,46,10.4,p2); [cyl(X_-21+k*6,1.0,35.6,45) for k in range(8)] if 0 else [ (archp(X_-20+k*5.72,1.8,37,45),fill(GL if not DAY else p4,.9 if not DAY else .6)) for k in range(8) if abs(k-3.5)>1.4]; rect(X_-24.4,33.4,48.8,1.5,p1); [rect(X_-23+k*2.3,34.9,1.1,.8,GO2) for k in range(20)]
    path((X_-21,33.6),(X_-20.6,22,X_-10,15.4,X_,15),(X_+10,15.4,X_+20.6,22,X_+21,33.6)); fill(lg(X_-21,0,X_+21,0,(0,GO2,1),(.28,GO,1),(.6,GO2,1),(1,hz3(GO2,rgb('#1c3a4c'),.55),1)))
    for u in(-.84,-.56,-.28,0,.28,.56,.84): c.move_to(X_+u*20.6,33.4); c.curve_to(X_+u*20.4,24,X_+u*11,16.6,X_+u*1.6,15.1); c.set_line_width(.5); c.set_source_rgba(*(hz3(GO2,(0,0,0),.4)),.7); c.stroke()
    path((X_-14.6,31),(X_-14.4,24,X_-9,18.8,X_-5,17.4),(X_-9,20.6,X_-12,25,X_-12.6,31)); fill((1,1,.92),.45); rect(X_-21.6,32.6,43.2,1.3,GO)
    rect(X_-2,13.2,4,2.2,p1); line([(X_,13.4),(X_,3.4)],.8,GO); c.move_to(X_-3,3.8); c.curve_to(X_-3,9.4,X_+3,9.4,X_+3,3.8); c.set_line_width(.75); c.set_source_rgb(*GO); c.stroke(); [poly([(X_+d-.9,4.6),(X_+d,1.2),(X_+d+.9,4.6)],GO) for d in(-3,0,3)]; lit(X_,6,13,.7,(1,.86,.5))
    # side halls with their own small domes, joined by arched bridges
    for sx,h in((-1,0),(1,2)):
        x=X_+sx*66; rect(x-10,52+h,20,30,p2); rect(x+2,52+h,8,30,p3,.5); rect(x-11,51+h,22,1.3,p1); path((x-9.4,51+h),(x-9,43+h,x-4,41+h,x,40.8+h),(x+4,41+h,x+9,43+h,x+9.4,51+h)); fill(lg(x-9,0,x+9,0,(0,p2,1),(.3,p1,1),(1,p3,1))); line([(x,41+h),(x,36.6+h)],.6,GO); dot(x,36.4+h,.9,GO)
        for j in range(2): [ (archp(x+d,1.7,56+h+j*10,62+h+j*10),fill(GL if not DAY else p4,.9 if not DAY else .6)) for d in(-5.6,0,5.6)]
        lit(x,62,22,.3)
    # a toppled arcade and leaning columns in front, half taken by the reef
    f1,f2,f3,f4=[rgb(k) for k in (('#fbfbe8','#cfe0cc','#86aea6','#3a6670') if DAY else ('#8fd6da','#3f7a98','#204a72','#0e2348'))]
    def rcol(x,y,w,h,an=0,brk=1,seed=1):
        q=random.Random(seed); c.save(); c.translate(x,y); c.rotate(an); c.rectangle(-w,-h,2*w,h); fill(lg(-w,0,w,0,(0,f2,1),(.3,f1,1),(.66,f2,1),(1,f4,1))); [line([(d*w,-h+.4),(d*w,-1)],.22,f4,.55) for d in(-.55,-.15,.3,.65)]; rect(-w*1.45,-1.6,w*2.9,1.8,f2); rect(-w*1.45,-1.6,w*2.9,.45,f1)
        if brk: poly([(-w,-h),(-w*.4,-h-1.4),(.1*w,-h-.2),(w*.6,-h-1.8),(w,-h),(w,-h+.6),(-w,-h+.6)],f2)
        else: rect(-w*1.6,-h-1.8,w*3.2,1.9,f1); [dot(sg*w*1.25,-h-.6,w*.42,f2) or dot(sg*w*1.25,-h-.6,w*.2,f4) for sg in(-1,1)]
        for _ in range(7): dot(q.uniform(-w,w),-q.uniform(0,h*.6),q.uniform(.4,.9),P2(q.choice(['#1c5a66','#2a7a78']),q.choice(['#4fa07c','#76b88a','#e88a7a'])))
        c.restore()
    for k,(x,y,w,h,an,b) in enumerate(((432,90,2.2,26,0,0),(446,90,2.2,26,0,0),(460,90,2.2,19,0,1),(474,90,2,9,0,1),(676,90,2.3,29,0,0),(691,90,2.3,29,0,0),(706,90,2.2,15,0,1),(724,91,2.1,23,.24,1))): rcol(x,y,w,h,an,b,k)
    for x0,x1,y in((428.6,449.4,62.2),(672.4,694.6,59.2)): rect(x0,y-3.4,x1-x0,3.6,f2); rect(x0-.8,y-3.9,x1-x0+1.6,1,f1); poly([(x1,y-3.4),(x1+3,y-1.6),(x1+1,y+.2),(x1,y+.2)],f3)
    # a sea-king of stone, waist deep in the sand
    def king(x,y,s,m=1):
        c.save(); c.translate(x,y); c.scale(s*m,s); lit(0,-16,26,.35); path((-9,0),(-9.6,-9,-8.6,-15,-6.4,-17.6),(-3,-19,3,-19,6.4,-17.6),(8.6,-15,9.4,-9,8.6,0)); fill(lg(-9,0,9,0,(0,f2,1),(.35,f1,1),(1,f3,1))); [c.move_to(-7+k*2.6,-2) or c.curve_to(-6+k*2.4,-7,-3+k*2,-11,1+k*1.4,-16) or c.set_line_width(.4) or c.set_source_rgba(*f4,.6) or c.stroke() for k in range(5)]
        path((-7,-17),(-10.6,-15,-11.6,-9,-10.4,-4.6),(-8.6,-4.6),(-8.4,-8.6,-7,-12,-5,-14)); fill(f2); path((6.4,-17.4),(10,-17.6,12.8,-19.4,13.6,-22.4),(15,-22),(14.6,-17.6,11,-13.6,6.6,-13)); fill(f1)
        rect(13.6,-36,1.1,38,GO); c.move_to(11,-37); c.curve_to(11,-32.6,17.3,-32.6,17.3,-37); c.set_line_width(.95); c.set_source_rgb(*GO); c.stroke(); [poly([(q-1,-36),(q,-40.4),(q+1,-36)],GO) for q in(11,14.15,17.3)]; dot(14.2,-22.4,1.5,f1)
        path((-3.8,-22.6),(-4.4,-27.4,-2.4,-29.4,0,-29.4),(2.8,-29.4,4.4,-27.2,3.8,-22.6),(3.4,-18,1.2,-14.4,0,-12.8),(-1.6,-14.4,-3.6,-18,-3.8,-22.6)); fill(f2); path((-2.6,-27),(-2.8,-24,-2.2,-21.6,0,-21.2),(2.4,-21.6,2.9,-24,2.6,-27),(1,-28.4,-1,-28.4,-2.6,-27)); fill(f1); rect(-1.9,-25.4,1.3,.5,f4); rect(.6,-25.4,1.3,.5,f4); line([(0,-25),(.3,-23.2)],.35,f4); [c.move_to(d,-21) or c.curve_to(d*1.3,-18.4,d*.6,-16,d*.2,-13.6) or c.set_line_width(.35) or c.set_source_rgba(*f4,.7) or c.stroke() for d in(-2.6,-1.2,.2,1.5,2.8)]
        [poly([(d-.8,-28.6),(d,-32.2),(d+.8,-28.6)],GO) for d in(-3,-1.5,0,1.5,3)]; rect(-3.8,-29.2,7.6,1.1,GO); c.restore()
    king(392,90,1.0); 
    # sand, reef, weed
    path((280,88),(340,85.4,400,86.8,460,87),(540,84.8,620,87.4,690,86),(740,84.6,780,86,812,87.4),(812,96),(280,96)); fill(lg(0,84,0,94,(0,P2('#274a72','#cfe6c6'),1),(1,P2('#142c52','#8fc0b0'),1)))
    CORAL=[('#ff7a6e','#ffb0a0'),('#f2a33c','#ffd890'),('#d8589c','#ff9cc8'),('#8c62d0','#c4a0f4'),('#3fb8a0','#8ff0d4'),('#ffd45a','#fff0b0')] if DAY else [('#b8407c','#ff8cc8'),('#2a8cc0','#7ce6ff'),('#7a3cc8','#c890ff'),('#1c9c8c','#6cffe0'),('#c06a3c','#ffc08a'),('#3050c0','#88a8ff')]
    def coral(x,y,s,seed):
        q=random.Random(seed); a,b=[rgb(k) for k in q.choice(CORAL)]; kd=q.randrange(4); (not DAY) and rgl(x,y-3*s,7*s,b,.38)
        if kd==0:
            def br(px,py,an,l,w,n):
                ex,ey=px+math.sin(an)*l,py-math.cos(an)*l; c.set_line_cap(1); line([(px,py),(ex,ey)],w,a); line([(px-.15*w,py),(ex-.15*w,ey)],w*.35,b); dot(ex,ey,w*.6,b)
                if n: [br(ex,ey,an+d+q.uniform(-.15,.15),l*.74,w*.76,n-1) for d in(-.5,.5)]
            br(x,y,q.uniform(-.1,.1),2.7*s,1.1*s,3); c.set_line_cap(0)
        elif kd==1:
            for d in(-1.6,0,1.6): h=q.uniform(4,7.6)*s; rect(x+d*s-.75*s,y-h,1.5*s,h,a); rect(x+d*s-.75*s,y-h,.5*s,h,b); oval(x+d*s,y-h,.95*s,.45*s,b); oval(x+d*s,y-h,.5*s,.22*s,hz3(a,(0,0,0),.5))
        elif kd==2: path((x-4*s,y),(x-4.4*s,y-4.6*s,x+4.4*s,y-4.6*s,x+4*s,y)); fill(a); [c.arc(x+q.uniform(-2.6,2.6)*s,y-q.uniform(.6,2.8)*s,.42*s,0,7) or fill(b) for _ in range(14)]
        else:
            for u in np.linspace(-1.15,1.15,13): line([(x,y),(x+math.sin(u)*5.4*s,y-math.cos(u)*5.8*s)],.5*s,a if int(u*9)%2 else b)
            for R_ in(2.4,3.9,5.2): c.arc(x,y,R_*s,-math.pi/2-1.15,-math.pi/2+1.15); c.set_line_width(.32*s); c.set_source_rgb(*a); c.stroke()
    def kelp(x,y,h,seed):
        q=random.Random(seed); ph=q.uniform(0,6); f=lambda t:(x+math.sin(t*4.2+ph)*1.9*(.3+t),y-h*t); a,b=P2('#134a52','#2f8a5c'),P2('#2a8a7c','#7cc26a'); line([f(t/20) for t in range(21)],.6,a)
        for k in range(int(h/1.7)): t=(k+1)*1.7/h; px,py=f(min(t,1)); sg=1 if k%2 else -1; path((px,py),(px+sg*1.4,py-1.2,px+sg*3,py-1.2,px+sg*4.2,py-2.8),(px+sg*3,py+.2,px+sg*1.4,py+.5,px,py)); fill(b if k%3 else a)
    for k,x in enumerate([302,310,317,329,341,356,752,764,771,783,790,779,322]): kelp(x,90,r.uniform(24,50)*(1.0 if x<345 or x>760 else .62),k)
    for k in range(66):
        x=r.uniform(290,800); abs(x-X_)<17 or coral(x,90.6+r.uniform(-1.2,.8),r.uniform(.42,.95)*(.75+.5*abs(x-544)/256),100+k)
    # fish in schools, a ray, a turtle, jellyfish, bubbles
    def fish(x,y,s,m,co): c.save(); c.translate(x,y); c.scale(s*m,s); path((-2,0),(-1,-1.2,1,-1.1,2,0),(1,1.1,-1,1.2,-2,0)); fill(co); poly([(1.7,0),(3.1,-1.1),(3.1,1.1)],co); dot(-1.2,-.2,.2,(0,0,0)); c.restore()
    for cx,cy,n,m,co,sp in((646,24,34,1,'#ffd45a',15),(480,42,22,-1,'#ffffff',11),(712,42,18,1,'#ff8a5a',9),(368,48,14,-1,'#8ff0ff',9)):
        for _ in range(n): x,y=cx+r.gauss(0,sp),cy+r.gauss(0,sp*.24); fish(x,y+(x-cx)*.10,r.uniform(.75,1.15),m,hz3(rgb(co),FZ,.12 if DAY else .35))
    def ray(x,y,s): a,b=P2('#2a5088','#2f6a88'),P2('#5f9ad0','#7cc0cc'); c.save(); c.translate(x,y); c.scale(s,s); path((-15,-3.4),(-9,-5.4,-4,-4.4,-1.6,-4.8),(0,-6.4,1.6,-4.8),(4,-4.4,9,-5.4,15,-3.4),(9,-1,4,2.6,.8,4.6),(-.8,4.6),(-4,2.6,-9,-1,-15,-3.4)) if 0 else path((-15,-3.4),(-9,-5.6,-4,-4.6,-1.6,-4.8),(0,-6.2),(1.6,-4.8),(4,-4.6,9,-5.6,15,-3.4),(9,-1,4,2.6,.8,4.6),(-.8,4.6),(-4,2.6,-9,-1,-15,-3.4)); fill(a); path((-9,-3.8),(-4,-3.6,4,-3.6,9,-3.8),(5,-1.4,2,1.4,0,3),(-2,1.4,-5,-1.4,-9,-3.8)); fill(b,.6); c.move_to(0,4.4); c.curve_to(1,8,-.6,11,1.4,14); c.set_line_width(.42); c.set_source_rgb(*a); c.stroke(); c.restore()
    ray(716,21,.95); ray(752,30,.5)
    def turtle(x,y,s): c.save(); c.translate(x,y); c.scale(s,s); sk=P2('#3f8a8c','#8fc08a'); path((-3,.4),(-6,2.4,-8,5.4,-7.4,7.6),(-5,6.4,-2,4,0,1.6)); fill(sk); path((3,1),(6,2.4,7.4,4,7.2,5.4),(5,4.8,3,3,2,1.6)); fill(sk); oval(-7,-1,1.9,1.4,sk); dot(-7.8,-1.3,.25,(0,0,0)); path((-5.4,.6),(-4.4,-4.4,4,-4.8,6.2,.2),(3,2,-2,2,-5.4,.6)); fill(P2('#2a5a68','#5a8a58')); [line([(a_,-3.2),(a_+.8,.8)],.35,P2('#6cc0b8','#c4dc9c')) for a_ in(-2.6,0,2.6)]; line([(-4.4,-1.2),(5.2,-1.2)],.35,P2('#6cc0b8','#c4dc9c')); c.restore()
    turtle(496,26,.95)
    def jelly(x,y,s,co):
        rgl(x,y,9*s,co,.6 if not DAY else .22); path((x-3*s,y),(x-3*s,y-4.4*s,x+3*s,y-4.4*s,x+3*s,y),(x+1.6*s,y+.7*s,x-1.6*s,y+.7*s,x-3*s,y)); fill(co,.72); path((x-1.8*s,y-.8*s),(x-1.7*s,y-3*s,x-.2*s,y-3.2*s,x+.4*s,y-3.1*s),(x-.8*s,y-2.4*s,x-1.2*s,y-1.6*s,x-1.2*s,y-.8*s)); fill(WHT,.6)
        for d in(-2,-1,0,1,2): c.move_to(x+d*s,y+.2*s); c.curve_to(x+d*s+1*s,y+3*s,x+d*s-1*s,y+5*s,x+d*s*1.1,y+(8+d%2)*s); c.set_line_width(.32*s); c.set_source_rgba(*co,.7); c.stroke()
    for x,y,s,co in((626,43,.9,(1,.62,.86)),(642,34,.6,(.72,.72,1)),(470,20,.7,(.6,1,.95)),(337,30,.8,(1,.66,.9)),(761,17,.6,(.6,1,.95))): jelly(x,y,s,co)
    for _ in range(70): x=r.choice([436,520,600,684,740,360])+r.gauss(0,7); y=r.uniform(6,86); s_=r.uniform(.35,1.2); c.arc(x,y,s_,0,7); c.set_line_width(.2); c.set_source_rgba(1,1,1,.7); c.stroke(); dot(x-s_*.35,y-s_*.35,s_*.28,WHT,.8)
    # pearl and coral-stone stands: a row of great scallop shells, twisted columns and a spiral tower
    PR1,PR2,PR3,PR4=[rgb(k) for k in (('#fffaf0','#f2d9cc','#d09a98','#7a5a6c') if DAY else ('#9fe4e8','#4a7ea4','#2c5080','#101f44'))]; TQ,TQ2=P2('#2fd0c0','#3fb6b0'),P2('#17708c','#237f8a')
    def shell(x,y,R,h):
        path((x-R,y),(x-R*1.04,y-h*.62,x-R*.6,y-h,x,y-h*1.04),(x+R*.6,y-h,x+R*1.04,y-h*.62,x+R,y)); fill(lg(0,y-h,0,y,(0,PR1,1),(.6,PR2,1),(1,PR3,1)))
        for k in range(-5,6): u=k/5.4; ex,ey=x+math.sin(u*1.5)*R*1.0,y-h*(.12+.9*math.cos(u*1.5)); line([(x+u*2.2,y),(ex,ey)],.55,PR3,.85); line([(x+u*2.2-.35,y),(ex-.35,ey)],.3,PR1,.9)
        for k in range(-5,6): u=k/5.4; dot(x+math.sin(u*1.5)*R*1.0,y-h*(.12+.9*math.cos(u*1.5)),1.15,PR1)
        dot(x,y-1,1.7,PR1); dot(x-.4,y-1.4,.6,WHT)
    def arc(s,X):
        band(lambda x:ct(x)+2,upT,P2('#0c2a50','#2f7f94'),1,4)
        for q in range(0,20):
            x=X(q*17+11.5); y=upT(x); archp(x,5.6,y-15,y); fill(P2('#0a1c40','#1c5a74')); rect(x-5.6,y-5,11.2,5,TQ2,.6); (not DAY) and rgl(x,y-6,12,(.35,1,.88),.55)
        for q in range(0,20):
            x=X(q*17+3); t=ct(x)+12; b=upT(x)+.3; shaft(x,2.3,t,b,PR1,PR2,PR4); [line([(x-2.3,yy+2),(x+2.3,yy)],.55,PR3,.8) for yy in np.arange(t+1,b-2,2.3)]; rect(x-3.4,b-1.6,6.8,1.7,PR1); rect(x-3.2,t-1.2,6.4,1.5,PR1)
        band(lambda x:ct(x)+9.6,lambda x:ct(x)+12.2,PR2,1,4); cv(lambda x:ct(x)+9.5,.8,PR1); cv(lambda x:ct(x)+12.4,.5,PR4,.6); [dot(x,ct(x)+10.9,.7,TQ) for x in np.arange(1,W,4.25)]
        for q in range(-1,20): x=X(q*17+3+8.5-8.5); shell(x,ct(x)+9.8,8.9,12.6)
    def tower(s,X):
        a,b=X0-29,X0+3; bt=lowT(X0)+2; l_,h_=tw_box(X,a,b,0,0); m=(l_+h_)/2; q=random.Random(3); lit(m,40,40,.30)
        N=9; 
        for k in range(N):   # coils of a turret shell
            y1=bt-(bt-14)*(1-(1-(k)/N)**1.0)*1.0; y0=bt-(bt-14)*((k+1)/N); w1=17*(1-.70*k/N); w0=17*(1-.70*(k+1)/N); path((m-w1,y1-1),(m-w1*1.10,(y0+y1)/2,m-w0*1.06,y0+1.4,m-w0,y0),(m+w0,y0-1.6),(m+w0*1.08,y0+.6,m+w1*1.12,(y0+y1)/2-.6,m+w1,y1-2.6),(m+w1*.4,y1+1,m-w1*.4,y1+1.8,m-w1,y1-1)); fill(lg(m-w1,0,m+w1,0,(0,PR2,1),(.3,PR1,1),(.68,PR2,1),(1,PR4,1)))
            c.move_to(m-w1,y1-1); c.curve_to(m-w1*.4,y1+1.8,m+w1*.4,y1+1,m+w1,y1-2.6); c.set_line_width(.9); c.set_source_rgb(*PR3); c.stroke(); [line([(m+u*w1,y1-.4-1.6*(u>0)*u),(m+u*w0*1.02,y0+.8)],.3,PR3,.5) for u in(-.7,-.4,-.1,.2,.5,.8)]
            if k in(1,3,5): archp(m-1,2.7-k*.25,(y0+y1)/2-3.2,(y0+y1)/2+2.6); fill(PR1); archp(m-1,1.9-k*.2,(y0+y1)/2-2.4,(y0+y1)/2+2.6); fill(P2('#7cffe0','#2f7f94')); lit(m-1,(y0+y1)/2,9,.6)
        dot(m,11,3.2,P2('#d8fff4','#fffdf4')); dot(m-.9,10.1,1.1,WHT); lit(m,11,16,.9); [poly([(m+d-1,14),(m+d*2.0,7.4),(m+d+1,14)],GO) for d in(-2.6,2.6)]
        for _ in range(16): dot(m+q.uniform(-17,17),bt-abs(q.gauss(0,5)),q.uniform(.8,1.7),rgb(q.choice(CORAL)[0]))
    def front(s,X): band(clubT,lowT,PR2); cv(lambda x:clubT(x)+.4,.9,PR1); cv(lambda x:ribT(x)-.3,.6,PR1); [ (c.arc(x,clubT(x)+6.6,3.4,math.pi,0),c.close_path(),fill(TQ if i%2 else TQ2),c.arc(x,clubT(x)+6.6,1.7,math.pi,0),c.close_path(),fill(PR1)) for i,x in enumerate(np.arange(3,W,7.4))]
    def rim(): band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.7,PR2); cv(lambda x:lowT(x)-2.6,.7,PR1); cv(lambda x:lowT(x)+.8,.4,PR4,.7); [dot(x,lowT(x)-1,.8,TQ if i%2 else PR1) for i,x in enumerate(np.arange(1,W,4.25))]; [coral(x,lowT(x)-2.2,.42,900+x) for x in range(X0+44,W-X0-40,19)]
    stands(arc,tower,front,P2('#0c2a50','#2f7f94'),rim,bnk=(70,172),bh=10,cut=11)
    if not DAY: band(ct,wall,(.10,.55,.75),.10)
    else: band(ct,wall,(.20,.75,.80),.13)
exec(open(HERE+'/draw5b.py').read()) if KIND not in('greatwall','washington','atlantis') else None
j=J0; field_side(); j=J0
if KIND=='greatwall': [rect(x+.8,wall(x)+2.2,6.9,.9,RD if i%2 else GD,.8) for i,x in enumerate(np.arange(0,W,8.5))]
if KIND=='washington': [star(x+4.2,wall(x)+4.6,1.5,M1,.85) for x in np.arange(0,W,17)]; [rect(x+.8,wall(x)+1.7,15.4,.6,RE,.8) for x in range(0,W,17)]
if KIND=='atlantis': [ (c.move_to(x,wall(x)+4),c.curve_to(x+2,wall(x)+1.6,x+4,wall(x)+1.6,x+4.3,wall(x)+4),c.curve_to(x+5,wall(x)+5.6,x+7,wall(x)+5.4,x+8.5,wall(x)+4),c.set_line_width(.7),c.set_source_rgba(*TQ,.8),c.stroke()) for x in np.arange(0,W,8.5)]
j=J0; sys.argv=[sys.argv[0],sys.argv[1]+'/'+KIND+'-',sys.argv[2]]; exec(src[j:].replace("{sys.argv[1]}/{n}","{sys.argv[1]}{n}"))
