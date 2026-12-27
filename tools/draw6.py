# Draws the sixteen cities added in December 2026 with the same pieces as the others.
# usage: python3 draw6.py <folder> <night|day> <kind>. The mountain views come from terrain6/ranges.py. Original artwork.
import sys,os,textwrap
HERE=os.path.dirname(os.path.abspath(__file__)); s3=open(HERE+'/draw3.py').read()
W5={'seattle':('#0f1c26','#3f5a52','#9fe0d0','#eaf6f0'),'nashville':('#1c1018','#6e3a34','#ffb45a','#ffe8c0'),'boston':('#1a141c','#7a3a34','#ffd9a0','#ffffff'),'philadelphia':('#181824','#6d3a38','#ffdc9a','#fff6e0'),'stlouis':('#141a2a','#5f6d7c','#cfe0f4','#ffffff'),'losangeles':('#22142c','#a07a5c','#ffcf7a','#fff2d0'),'dallas':('#161a2a','#8a7c66','#9fe0b8','#ffffff'),'sanfrancisco':('#22141c','#8a3f30','#ffa06a','#ffe6d0'),'miami':('#1a1234','#4f9ca6','#ff8ad0','#fff0f6'),'minneapolis':('#161a28','#6d6a60','#ffd9a0','#f6ecd6'),'denver':('#1e1420','#7a4232','#ffb87a','#ffe8cc'),'atlanta':('#1a1620','#7a4a3c','#ffd2a0','#ffffff'),'paris':('#1a1a28','#8f8672','#ffdc94','#fffaf0'),'saltlake':('#181a2a','#77787e','#ffc89a','#ffffff'),'toronto':('#10182a','#52697e','#ff8a8a','#ffffff'),'moscow':('#200f1a','#7d2e2c','#ffd47a','#fff0dc')}
exec(s3[s3.index('src=open'):s3.index("if KIND in('island'")].replace("}[KIND]",","+",".join(f"'{k}':{v}" for k,v in W5.items())+"}[KIND]",1))
PKH=lambda n,d:d if DAY else n
J0=j
exec(textwrap.dedent(s3[s3.index('    def palm('):s3.index('    FAR=[')]))
def cv(f,w,col,a=1,x0=-9,x1=W+9,st=2): c.move_to(x0,f(x0)); [c.line_to(x,f(x)) for x in np.arange(x0+st,x1+st/2,st)]; c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
def dot(x,y,r_,col,a=1): c.arc(x,y,r_,0,7); c.set_source_rgba(*col,a); c.fill()
def path(*p):   # p: points, or 6-tuples for curves
    c.move_to(*p[0]); [c.curve_to(*q) if len(q)==6 else c.curve_to(*[u+(v-u)*2/3 for u,v in zip(c.get_current_point(),q[:2])],*[u+(v-u)*2/3 for u,v in zip(q[2:],q[:2])],*q[2:]) if len(q)==4 else c.line_to(*q) for q in p[1:]]; c.close_path()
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


# ---- city pieces ----
HB=HZ+1.4; HAZE=(.80,.87,.93) if DAY else (.24,.26,.46)
def setz(d,n): globals()['HAZE']=d if DAY else n
WN=lambda q:q.choice(LAMP)
def shapeb(x,w,h,top,b):   # the outline of a tower: returns points
    y=b-h; l,r_=x-w/2,x+w/2
    if top=='step': a=y+h*.10; e=y+h*.22; return [(l,b),(l,e),(x-w*.38,e),(x-w*.38,a),(x-w*.22,a),(x-w*.22,y),(x+w*.22,y),(x+w*.22,a),(x+w*.38,a),(x+w*.38,e),(r_,e),(r_,b)]
    if top=='pyr': return [(l,b),(l,y+w*.75),(x,y),(r_,y+w*.75),(r_,b)]
    if top=='spire': e=y+h*.16; return [(l,b),(l,e+w*.3),(x-w*.34,e),(x-w*.12,e-w*.12),(x,y),(x+w*.12,e-w*.12),(x+w*.34,e),(r_,e+w*.3),(r_,b)]
    if top=='slant': return [(l,b),(l,y),(r_,y+w*.7),(r_,b)]
    if top=='slantr': return [(l,b),(l,y+w*.7),(r_,y),(r_,b)]
    if top=='round': return [(l,b)]+[(x-w/2*math.cos(t),y+w*.45-w*.45*math.sin(t)) for t in np.linspace(0,math.pi,14)]+[(r_,b)]
    if top=='crown': return [(l,b),(l,y+w*.25),(x-w*.3,y),(x+w*.3,y),(r_,y+w*.25),(r_,b)]
    if top=='notch': return [(l,b),(l,y),(x-w*.2,y),(x-w*.2,y+w*.4),(x+w*.2,y+w*.4),(x+w*.2,y),(r_,y),(r_,b)]
    if top=='taper': return [(l,b),(x-w*.36,y),(x+w*.36,y),(r_,b)]
    return [(l,b),(l,y),(r_,y),(r_,b)]
def bld(x,w,h,co,top='',t=.1,win='grid',seed=1,b=None,lit=None,p=.55,wc=None,edge=1,needle=0):
    co=rgb(co) if isinstance(co,str) else co; b=HB if b is None else b; q=random.Random(seed*7+int(x*3)); a=hz3(co,HAZE,t); s_=tuple(v*(.70 if DAY else .66) for v in a); hi=tuple(min(1,v*1.16+.05) for v in a); y=b-h; P=shapeb(x,w,h,top,b)
    c.save(); c.move_to(*P[0]); [c.line_to(*k) for k in P[1:]]; c.close_path(); c.set_source(lg(x-w/2,0,x+w/2,0,(0,hi,1),(.10,a,1),(.66,a,1),(.665,s_,1),(1,s_,1))); c.fill_preserve(); c.clip()
    wd=hz3(rgb(wc or '#5f7d95'),HAZE,t*.8)
    if win=='grid':
        for yy in np.arange(y+1.6,b-1,2.15):
            for xx in np.arange(x-w/2+.8,x+w/2-.9,1.75):
                if DAY: rect(xx,yy,.95,1.15,wd,.72)
                elif q.random()<p: rect(xx,yy,.95,1.15,lit or WN(q),q.uniform(.5,1)*(1-t*.6))
                else: rect(xx,yy,.95,1.15,(0,0,0),.16)
    elif win=='glass':
        for yy in np.arange(y+1,b,1.7): rect(x-w/2,yy,w,.62,wd if DAY else (.10,.14,.30),.62 if DAY else .5)
        c.rectangle(x-w/2,y,w,h); c.set_source(lg(x-w/2,y,x+w/2,b,(0,(1,1,1),.34 if DAY else .10),(.4,(1,1,1),.04),(.7,(1,1,1),.16 if DAY else .04),(1,(1,1,1),0))); c.fill()
        if not DAY: [q.random()<p*.8 and rect(xx,yy,q.choice([.9,1.8,2.7]),.8,lit or WN(q),q.uniform(.5,1)*(1-t*.6)) for yy in np.arange(y+1.4,b-1,1.7) for xx in np.arange(x-w/2+.6,x+w/2-1,1.9)]
    elif win=='vert':
        for xx in np.arange(x-w/2+.8,x+w/2-.4,1.55): rect(xx,y,.62,h,wd if DAY else (.08,.10,.24),.7)
        if not DAY: [q.random()<p and rect(xx,yy,.62,1.3,lit or WN(q),q.uniform(.5,1)*(1-t*.6)) for yy in np.arange(y+1.6,b-1,2.0) for xx in np.arange(x-w/2+.8,x+w/2-.4,1.55)]
    c.restore()
    if edge: c.move_to(*P[0]); [c.line_to(*k) for k in P[1:]]; c.set_line_width(.32); c.set_source_rgba(*(hi if DAY else hz3(WHT,a,.62)),.75); c.stroke()
    if top=='' and w>5: rect(x-w*.22,y-1.4,w*.34,1.5,s_); rect(x+w*.20,y-.9,w*.12,1,s_)
    if needle: line([(x,y+.4),(x,y-needle)],.5,a); (not DAY) and (dot(x,y-needle,.5,(1,.3,.3)),rgl(x,y-needle,3.4,(1,.3,.3),.8))
def rows(seed,cols,layers,x0=284,x1=806,hf=lambda x:1,wins=('grid','glass','vert'),tops=('','','','step','crown'),gap=(-.4,.6)):   # the ordinary buildings, far rows first
    q=random.Random(seed)
    for h0,h1,w0,w1,t in layers:
        x=x0
        while x<x1: w=q.uniform(w0,w1); bld(x+w/2,w,q.uniform(h0,h1)*hf(x+w/2),q.choice(cols),q.choice(tops),t,q.choice(wins),q.randrange(999),p=.5); x+=w+q.uniform(*gap)
TG=lambda:[P2(a,b) for a,b in(('#0f2c2c','#2f6b3c'),('#143632','#417f46'),('#1a433a','#5b984e'))]
def treeline(y,s,x0=284,x1=806,st=2.7,cols=None,seed=9,skip=lambda x:False):
    q=random.Random(seed); cols=cols or TG()
    for x in np.arange(x0,x1,st):
        if skip(x): continue
        z=q.uniform(.8,1.3)*s; xx=x+q.uniform(-1,1); yy=y+q.uniform(-.6,.6); k=q.randrange(len(cols)); dot(xx,yy,z,cols[k]); dot(xx-z*.25,yy-z*.3,z*.5,hz3(cols[k],WHT,.16 if DAY else .06))
def pines(y,x0,x1,st,h,cols=None,seed=4):
    q=random.Random(seed); cols=cols or [P2('#0c2a30','#23563a'),P2('#103438','#2f6b45')]
    for x in np.arange(x0,x1,st):
        z=h*q.uniform(.7,1.2); xx=x+q.uniform(-1,1); k=q.choice(cols)
        for u in range(4): poly([(xx-z*(.30-.055*u),y-z*u*.2),(xx,y-z*(.42+u*.195)),(xx+z*(.30-.055*u),y-z*u*.2)],k); poly([(xx-z*(.30-.055*u),y-z*u*.2),(xx,y-z*(.42+u*.195)),(xx-z*.02,y-z*u*.2)],hz3(k,WHT,.13 if DAY else .05))
def skyglow(top,bot,a=.4,y0=8,y1=80): (not DAY) and (c.rectangle(280,y0-4,530,y1-y0+6),fill(lg(0,y0,0,y1,(0,top,0),(1,bot,a))))
def sailb(x,y,s,m=1,col=None): c.save(); c.translate(x,y); c.scale(s*m,s); poly([(-5,0),(5,0),(6.4,-1.6),(-5.6,-1.6)],P2('#8794c4','#ffffff')); line([(-.4,-1.6),(-.4,-15)],.4,P2('#6d7bb0','#7a838e')); path((-1,-2.2),(-1.4,-8,-1,-12,-.7,-14.6),(-3.6,-9,-5,-5,-5.8,-2.4)); fill(P2('#8f9cc8','#e9edf2')); path((0,-2.2),(0,-14.6),(3,-10.6,5.6,-6,6.4,-2.4)); fill(col or P2('#c9d3f0','#ffffff')); c.restore()
def glowdots(L,R_=3,a=.7,col=(1,.85,.5)): [ (dot(x,y,.55,(1,.95,.78) if not DAY else WHT),(not DAY) and rgl(x,y,R_,col,a)) for x,y in L]
def capitol(x,y,k,gold=True,wing=30,M=None,green=False,col6=True):   # a domed statehouse, side wings and a portico
    M1,M2,M3=M or [P2(a,b) for a,b in(('#fff0d2','#ffffff'),('#cbb498','#e2dfd8'),('#74688c','#a9a9ae'))]; G1,G2,G3=[P2(a,b) for a,b in((('#ffe08a','#ffe07a'),('#e0a63c','#e8b437'),('#8a5a2c','#a8761f')) if gold else (('#a8d8c4','#b4dccb'),('#5f9c8c','#74ab9a'),('#2f5560','#467a6c')) if green else (('#e2e6f4','#f6f6f2'),('#a8a8c0','#cfd2d4'),('#5a5a80','#92979c')))]
    (not DAY) and rgl(x,y-16*k,40*k,(1,.86,.6),.55); c.save(); c.translate(x,y); c.scale(k,k); GL=(1,.88,.6) if not DAY else rgb('#5f7088')
    for a_,b_,h in((-wing,-wing+9,12.4),(wing-9,wing,12.4),(-wing+9,-9,10.6),(9,wing-9,10.6),(-9,9,12.6)):
        rect(a_,-h,b_-a_,h,M2); rect(a_,-h,b_-a_,.7,M1); rect(b_-.8,-h,.8,h,M3,.6); rect(a_-.3,-h-1,b_-a_+.6,1.1,M1); [rect(q_,-h+2.2,1,2.8,GL) or rect(q_,-h+6.4,1,2.6,GL) for q_ in np.arange(a_+1.2,b_-1.2,2.2)]
    rect(-8.6,-11.4,17.2,9.4,M3); [shaft(d,.62,-11.6,-2,M1,M2,M3) for d in(-7.6,-4.6,-1.5,1.5,4.6,7.6)]; rect(-9.4,-13,18.8,1.6,M1); poly([(-9.6,-13),(9.6,-13),(0,-17)],M2); line([(-9.6,-13),(0,-17),(9.6,-13)],.5,M1); [rect(-9-d,-2+d*.7,18+2*d,.8,M1 if d%2==0 else M2) for d in range(3)]
    rect(-7.4,-18.8,14.8,4.6,M2); rect(-7.8,-19.4,15.6,.8,M1); rect(-6.4,-26,12.8,6.8,GL if not DAY else M3); [shaft(-6.6*math.cos(u),.42,-26,-19.4,M1,M2,M3) for u in np.linspace(0,math.pi,12)]; rect(-7.2,-27,14.4,1.2,M1); rect(-6.2,-28.6,12.4,1.8,M2)
    path((-6.3,-28.4),(-6.3,-34,-3.6,-37.6,-1.4,-38.2),(1.4,-38.2),(3.6,-37.6,6.3,-34,6.3,-28.4)); fill(lg(-6.4,0,6.4,0,(0,G2,1),(.3,G1,1),(.62,G2,1),(1,G3,1))); [ (c.move_to(u*6.2,-28.5),c.curve_to(u*6.2,-33.6,u*3.6,-37,u*1.4,-38),c.set_line_width(.3),c.set_source_rgba(*G3,.6),c.stroke()) for u in(-.75,-.4,0,.4,.75)]
    rect(-1.8,-38.9,3.6,.9,M1); rect(-1.2,-42,2.4,3.2,GL if not DAY else M3); [rect(d,-42,.4,3.2,M1) for d in(-1.3,-.2,.9)]; path((-1.5,-42),(-1.4,-44,1.4,-44,1.5,-42)); fill(G2); line([(0,-43.6),(0,-46.6)],.45,G2); dot(0,-46.8,.5,G1); c.restore()
def catbridge(x0,x1,T,yd,ht,col,col2,sag=.9,hang=2.1,deck=1.5,wd=2.4,feet=6,xbar=2,twr=None,lamps=True,cc=None):   # suspension bridge: T towers, ht their height above the deck
    cc=cc or col; ends=[x0]+list(T)+[x1]
    for k in range(len(ends)-1):
        a,b=ends[k],ends[k+1]; ya=yd-(ht if k>0 else 0); yb=yd-(ht if k<len(ends)-2 else 0); mid=0<k<len(ends)-2
        f=(lambda u:(yd-ht)+(ht-1.6)*(1-(2*u-1)**2)*sag) if mid else (lambda u:ya+(yb-ya)*u+ht*.16*math.sin(math.pi*u))
        pts=[(a+(b-a)*u,f(u)) for u in np.linspace(0,1,46)]; line(pts,.75,cc); [line([(a+(b-a)*u,f(u)),(a+(b-a)*u,yd)],.16,cc,.75) for u in np.arange(hang/(b-a),1,hang/(b-a))]; (lamps and not DAY) and [dot(px,py,.34,(1,.95,.8)) for px,py in pts[::2]]
    rect(x0,yd,x1-x0,deck,col); rect(x0,yd,x1-x0,.4,hz3(col,WHT,.35)); rect(x0,yd+deck,x1-x0,.5,col2)
    for t_ in T:
        if twr: twr(t_); continue
        for d in(-wd,wd): rect(t_+d-.75,yd-ht-1,1.5,ht+feet+1,col); rect(t_+d+.25,yd-ht-1,.5,ht+feet+1,col2)
        for k in range(xbar+1): rect(t_-wd,yd-ht+k*(ht/(xbar+1)),2*wd,1.3,col); rect(t_-wd,yd-ht+k*(ht/(xbar+1))+1,2*wd,.4,col2)
        (not DAY) and rgl(t_,yd-ht*.5,ht*.8,cc if max(cc)>.5 else (1,.7,.4),.35)
def archbridge(x0,x1,n,yt,yb,M1,M2,M3,rail=1.1,pier=2.0):   # stone arches over water
    w=(x1-x0)/n; rect(x0,yt,x1-x0,yb-yt,M2); bricks(x0,x1,yt+1,yb,M3,1.3,3.4,.45)
    for k in range(n):
        a=x0+k*w+pier/2; b=x0+(k+1)*w-pier/2; m=(a+b)/2; c.move_to(a,yb+.4); c.line_to(a,yb-1.4); c.curve_to(a,yt+1.4,b,yt+1.4,b,yb-1.4); c.line_to(b,yb+.4); c.close_path(); fill(P2('#0c1230','#3d5a6c')); c.move_to(a,yb-1.4); c.curve_to(a,yt+1.4,b,yt+1.4,b,yb-1.4); c.set_line_width(.7); c.set_source_rgb(*M1); c.stroke()
    rect(x0,yt-.8,x1-x0,1.2,M1); [rect(x,yt-2,.5,1.4,M1) for x in np.arange(x0,x1,1.7)]; rect(x0,yt-2.3,x1-x0,.5,M1)
# ---- the stands: a facade of its own for each city, and the gate at the open end ----
def facade(P,win='arch',roof='rail',GLW=None,glow=(1,.76,.42),brick=None,orn=None,every=17,pier=True):
    M1,M2,M3,M4=P[:4]; GLW=GLW or ((1,.80,.46) if not DAY else rgb('#56687e')); top=lambda x:ct(x)+2.6
    def arc(s,X):
        band(top,upT,M2,1,4); brick and bricks(-6,W+6,3.4,26,M3,1.9,4.4,.40,top); cv(lambda x:upT(x)-.9,1.4,M1)
        for q in range(0,int(330/every)+1):
            x=X(q*every+3); t=top(x)+5.2; b=upT(x)-2.6; 
            if win in('arch','point'): archp(x,3.9,t-1.2,b+.4,.4 if win=='point' else 0); fill(M1); archp(x,3,t,b,.4 if win=='point' else 0); fill(GLW); line([(x,t),(x,b)],.45,M1); line([(x-3,(t+b)/2+1),(x+3,(t+b)/2+1)],.4,M1)
            elif win=='sash': rect(x-3.6,t-.6,7.2,b-t+1.2,M1); rect(x-2.8,t+.3,2.4,b-t-.6,GLW); rect(x+.4,t+.3,2.4,b-t-.6,GLW); rect(x-2.8,(t+b)/2,5.6,.5,M1); rect(x-4.4,b+.2,8.8,.9,M1); poly([(x-4.4,t-.6),(x,t-2.6),(x+4.4,t-.6)],M1)
            elif win=='glass': rect(x-6.2,t-1.6,12.4,b-t+2.2,GLW); [rect(x-6.2+k*2.48,t-1.6,.45,b-t+2.2,M1) for k in range(6)]; rect(x-6.2,(t+b)/2-.4,12.4,.5,M1); c.rectangle(x-6.2,t-1.6,12.4,b-t+2.2); fill(lg(x-6,t,x+6,b,(0,WHT,.42 if DAY else .12),(.5,WHT,.05),(1,WHT,.22 if DAY else .05)))
            elif win=='truss': rect(x-6.4,t-1.4,12.8,b-t+2,P2('#0f1a28','#6d8890')); line([(x-6.4,b+.6),(x,t-1.4),(x+6.4,b+.6)],1.0,M1); rect(x-6.4,b,12.8,.9,M1)
            elif win=='deco': [ (rect(x+d-1.1,t-2+abs(d)*.55,2.2,b-t+2-abs(d)*.55,M1),rect(x+d-.65,t-1.2+abs(d)*.55,1.3,b-t+1-abs(d)*.55,GLW)) for d in(-4.6,-2.3,0,2.3,4.6)]
            (not DAY) and rgl(x,(t+b)/2+1,10,glow,.45)
            if pier: xx=X(q*every+3+every/2); shaft(xx,1.6,top(xx)+3,upT(xx)-1.4,M1,M2,M3); rect(xx-2.4,top(xx)+2.4,4.8,1.1,M1); rect(xx-2.3,upT(xx)-2.2,4.6,1,M1)
        band(lambda x:top(x)-.8,lambda x:top(x)+2.8,M2,1,4); cv(lambda x:top(x)-.9,1.1,M1); cv(lambda x:top(x)+3,.5,M4,.55)
        if roof=='rail': [rect(x,top(x)-4.6,.9,3.8,M2) or rect(x,top(x)-4.6,.35,3.8,M1) for x in np.arange(-2,W+4,2.3)]; cv(lambda x:top(x)-4.8,1,M1)
        elif roof=='crenel': [rect(x,top(x)-3.6,4,3,M2) or rect(x,top(x)-3.6,4,.7,M1) for x in np.arange(-4,W+8,6.4)]
        elif roof=='canopy':   # a thin steel wing held up on struts
            for q in range(0,int(330/every)+1): xx=X(q*every+3+every/2); line([(xx,top(xx)),(xx-3.4,top(xx)-5.4)],.7,M3); line([(xx,top(xx)),(xx+3.4,top(xx)-5.4)],.7,M3)
            band(lambda x:top(x)-7,lambda x:top(x)-5,M1,1,4); cv(lambda x:top(x)-4.9,.5,M4,.7); (not DAY) and cv(lambda x:top(x)-4.4,1.2,glow,.55)
        elif roof=='slope':   # a pitched roof with ribs
            band(lambda x:top(x)-6.4,lambda x:top(x)+.4,M4 if len(P)<5 else P[4],1,4); [line([(x,top(x)-6.2),(x+(.9 if x>544 else -.9),top(x)+.4)],.35,M3,.7) for x in np.arange(-2,W,3)]; cv(lambda x:top(x)-6.4,1.1,M1); cv(lambda x:top(x)+.5,.9,M1)
        elif roof=='bulbs': [ (dot(x,top(x)-1.9,.62,(1,.96,.8)),(not DAY) and rgl(x,top(x)-1.9,3,(1,.8,.4),.5)) for x in np.arange(0,W,3.4)]
        if orn: [orn(X(q*every+3),top(X(q*every+3))) for q in range(0,int(330/every)+1)]
    return arc
def suites(P,mot=None,every=8.5,brick=False):
    M1,M2,M3,M4=P[:4]
    def front(s,X): band(clubT,lowT,M2); brick and bricks(-4,W+4,.8,10,M3,1.7,4.2,.4,clubT); cv(lambda x:clubT(x)+.4,1,M1); cv(lambda x:lowT(x)-.8,.9,M1); cv(lambda x:ribT(x)-.3,.6,M1); mot and [mot(x,clubT(x)+4.9) for x in np.arange(3,W,every)]
    return front
def rims(P,mot=None,every=8.5):
    M1,M2,M3,M4=P[:4]
    def rim(): band(lambda x:lowT(x)-2.6,lambda x:lowT(x)+.8,M2); cv(lambda x:lowT(x)-2.6,.8,M1); cv(lambda x:lowT(x)+.9,.4,M4,.6); mot and [mot(x,lowT(x)-.9) for x in np.arange(4,W,every)]
    return rim
def gate(P,t,draw,a=None,b=None,brick=None):   # a solid tower to draw on: gives its left, right, middle and foot
    M1,M2,M3,M4=P[:4]
    def tower(s,X):
        l_,h_=tw_box(X,X0-31 if a is None else a,X0+4 if b is None else b,0,0); bt=lowT(X0)+2; m=(l_+h_)/2; rect(l_,t,h_-l_,bt-t,M2); brick and bricks(l_,h_,t,bt,M3,1.8,4.4,.45); c.rectangle(l_,t,h_-l_,bt-t); fill(lg(l_,0,h_,0,(0,(1,1,1),.26 if DAY else .12),(.5,(1,1,1),0),(1,(0,0,0),.28))); draw(l_,h_,m,t,bt,s)
    return tower
def star(x,y,R_,col,a=1): poly([(x+math.sin(k*math.pi/5)*(R_ if k%2==0 else R_*.42),y-math.cos(k*math.pi/5)*(R_ if k%2==0 else R_*.42)) for k in range(10)],col,a)
def clockf(x,y,R_,face=None,ring=None): dot(x,y,R_*1.18,ring or P2('#d8b46a','#caa24a')); dot(x,y,R_,face or ((1,.97,.84) if not DAY else rgb('#fbf8ee'))); [line([(x+math.sin(k*math.pi/6)*R_*.92,y-math.cos(k*math.pi/6)*R_*.92),(x+math.sin(k*math.pi/6)*R_*.74,y-math.cos(k*math.pi/6)*R_*.74)],R_*.09,rgb('#2a2a3c')) for k in range(12)]; line([(x,y),(x,y-R_*.76)],R_*.13,rgb('#1c1c2c')); line([(x,y),(x-R_*.46,y+R_*.26)],R_*.16,rgb('#1c1c2c')); (not DAY) and rgl(x,y,R_*2.4,(1,.92,.66),.55)
def txt(t,x,y,sz,co,face='Poppins',bold=1,it=0): c.select_font_face(face,it,bold); c.set_font_size(sz); c.set_source_rgb(*co[:3]); e=c.text_extents(t); c.move_to(x-e[2]/2-e[0],y); c.show_text(t); fill(co)
def neon(pts,w,col,close=False):   # a glowing tube
    L=pts+[pts[0]] if close else pts
    if not DAY: line(L,w*4.2,col,.16); line(L,w*2.2,col,.30)
    line(L,w,col if not DAY else hz3(col,rgb('#6a4a4a'),.15)); (not DAY) and line(L,w*.4,WHT,.85)
exec(open(HERE+'/cities.py').read())
j=J0; field_side(); WALLM.get(KIND,lambda:0)()
j=J0; sys.argv=[sys.argv[0],sys.argv[1]+'/'+KIND+'-',sys.argv[2]]; exec(src[j:].replace("{sys.argv[1]}/{n}","{sys.argv[1]}{n}"))
