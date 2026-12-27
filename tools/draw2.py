# Draws the other default stadiums' stands with the same pieces as draw.py. usage: python3 draw2.py <folder> <night|day> <skyline|brick|canopy>. Original artwork.
import sys
src=open(__file__.replace('draw2.py','draw.py')).read(); i=src.index('# upper deck\n'); j=src.index('a=np.frombuffer'); exec(src[:i]); KIND=sys.argv[3]
def region(pts): c.save(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.clip()
def rect(x,y,w,h,col,a=1): c.rectangle(x,y,w,h); c.set_source_rgba(*col,a); c.fill()
def line(pts,w,col,a=1): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
def bank(x,y,cols=7,rows=2,pole=None):
    if pole:
        for d in(-2.6,2.6): line([(x+d,y+4),(x+d*1.5,pole)],.8,PK('#5f7fb4','#7c899c'))
        n=int((pole-y-4)/6)
        for k in range(n): a=y+4+k*6; line([(x-2.8,a),(x+3,a+6)],.4,PK('#5f7fb4','#7c899c')); line([(x+2.8,a),(x-3,a+6)],.4,PK('#5f7fb4','#7c899c'))
    w=cols*3.8+1.4; rect(x-w/2,y-2*rows,w,4*rows,PK('#13264d','#3b485d'))
    for a in range(cols):
        for b in range(rows): c.arc(x-(cols-1)*1.9+a*3.8,y-(rows-1)*1.9+b*3.8,1.45,0,7); c.set_source_rgb(*((.80,.86,.92) if DAY else (.97,.99,1))); c.fill()
def field_side():  # padded wall and the people in front of it, as in the first stadium
    k=src.index('# padded wall round the field'); exec(src[k:j],globals())
def glass(top,bot,step,seed,lit=.55):
    r=random.Random(seed); band(top,bot,PK('#081331','#4a586e')); x=-4
    while x<W+4:
        m=x+step/2; a,b=top(m)+1,bot(m)-1; on=r.random(); k=(lit+(1-lit)*on)*(.62 if DAY else 1); g=C.LinearGradient(0,a,0,b); g.add_color_stop_rgb(0,k,.86*k,.58*k); g.add_color_stop_rgb(1,.55*k,.40*k,.25*k)
        c.rectangle(x+.4,a,step-.8,b-a); c.set_source(g if on>.2 else C.SolidPattern(*((.40,.55,.70) if DAY else (.10,.17,.33)))); c.fill()
        for _ in range(r.randint(0,2)): px=x+r.uniform(1.2,step-1.2); c.arc(px,b-1.9,.6,0,7); c.rectangle(px-.8,b-1.4,1.6,1.4); c.set_source_rgba(.05,.06,.12,.85); c.fill()
        x+=step
if KIND=='skyline':
    lowT=lv(88,77); clubT=lv(80,66); ribT=lv(76,61); upT=lv(33,20); r=random.Random(5)
    # the city beyond the open end: three depths of towers, each with a lit face and a shaded side, a river, a bridge and the trees along the bank
    if not DAY: c.rectangle(300,20,490,70); g=C.LinearGradient(0,20,0,88); g.add_color_stop_rgba(0,.35,.45,.9,0); g.add_color_stop_rgba(1,1,.62,.36,.42); c.set_source(g); c.fill()
    GLS=['#5f8fb8','#6fa3c4','#4f7ea8','#83b2cc']; STN=['#d8c5a4','#c9ab86','#b98d6e','#e3d6c0','#a9b4c0','#8f9fb2']
    def tower(x,w,h,lay,r):
        hz=(.72,.38,0)[lay]; gl=r.random()<.5; base=rgb(r.choice(GLS if gl else STN)) if DAY else rgb(r.choice(['#14234d','#182a5a','#101d42','#1c2f63'])); far=(.70,.82,.92) if DAY else (.20,.24,.46); col=tuple(v+(f-v)*hz for v,f in zip(base,far)); sd=tuple(v*(.72 if DAY else .62)+(f-v)*0 for v,f in zip(col,far)); top=89-h; sw=max(1.6,w*.26); fw=w-sw
        def box(bx,bt,bw,bh):
            s_=bw*.26; rect(bx,bt,bw-s_,bh,col); rect(bx+bw-s_,bt,s_,bh,sd); rect(bx,bt,.6,bh,(1,1,1),.35 if DAY else .16); rect(bx,bt,bw-s_,.6,(1,1,1),.4 if DAY else .2)
            y=bt+2
            while y<87:
                if gl and DAY: rect(bx+.9,y,bw-s_-1.6,1.35,(.88,.96,1),(.5 if r.random()<.8 else .8)*(1-hz*.8)); rect(bx+bw-s_+.5,y,s_-.9,1.35,(.5,.66,.8),.45*(1-hz*.8))
                else:
                    xx=bx+1.1
                    while xx<bx+bw-1.3:
                        side=xx>bx+bw-s_-.4
                        if DAY: rect(xx,y,1,1.5,(.25,.36,.48),(.62 if not side else .4)*(1-hz*.75))
                        elif r.random()<.56: rect(xx,y,1,1.5,r.choice([(1,.84,.5),(1,.93,.74),(.72,.86,1),(1,.72,.42)]),(.5 if side else .95)*r.uniform(.6,1)*(1-hz*.55))
                        xx+=1.95
                y+=2.7
        k=r.random()
        if k<.34 and lay: box(x,top+h*.30,w,h*.70); box(x+w*.14,top+h*.12,w*.72,h*.18+.5); box(x+w*.28,top,w*.44,h*.12+.5); line([(x+w*.5,top),(x+w*.5,top-r.uniform(4,8))],.6,sd)
        elif k<.5 and lay: box(x,top,w,h); poly_([(x,top),(x+fw,top-w*.5),(x+w,top)],col); poly_([(x+fw,top-w*.5),(x+w,top),(x+fw,top)],sd)
        elif k<.62 and lay: box(x,top,w,h); poly_([(x+w*.1,top),(x+w*.5,top-6.5),(x+w*.9,top)],col); poly_([(x+w*.5,top-6.5),(x+w*.9,top),(x+w*.5,top)],sd); line([(x+w*.5,top-6),(x+w*.5,top-11)],.5,sd)
        else:
            box(x,top,w,h); rect(x+w*.2,top-2,w*.34,2,sd)
            if lay==2 and r.random()<.4: rect(x+w*.55,top-3,2.6,3,rgb('#7a5238') if DAY else (.10,.10,.2)); poly_([(x+w*.55-.4,top-3),(x+w*.55+1.3,top-4.6),(x+w*.55+3,top-3)],sd)
        if not DAY and k<.34 and lay==2: c.arc(x+w*.5,top-6,.7,0,7); c.set_source_rgb(1,.35,.38); c.fill()
    def poly_(p,col): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()
    r=random.Random(12)
    for lay,(h0,h1) in enumerate(((30,46),(32,58),(18,44))):
        x=322
        while x<766:
            w=r.uniform(8,14) if lay<2 else r.uniform(9,17); m=x+w/2; d=abs(m-544)/210; bump=1.22-.34*d if not 470<m<530 else .62 if lay==2 else 1; tower(x,w,min(80,r.uniform(h0,h1)*bump),lay,r); x+=w+(r.uniform(-.5,1) if lay<2 else r.uniform(0,6))
        rect(318,60,452,30,(.74,.86,.95) if DAY else (.30,.26,.5),(.16,.10,0)[lay])
    # river, with the towers' colors shivering in it, and a bridge over it
    c.rectangle(318,82.6,452,8); g=C.LinearGradient(0,82.6,0,90); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in ((0,'#1a2a5c','#4f97c4'),(1,'#0e1a40','#8ecbe4'))]; c.set_source(g); c.fill()
    for _ in range(260): x=r.uniform(318,770); y=r.uniform(83,89); rect(x,y,r.uniform(1.5,5),.35,r.choice([(1,.8,.45),(1,.92,.7),(.6,.8,1)]) if not DAY else r.choice([(1,1,1),(.35,.55,.7),(.85,.78,.66)]),r.uniform(.25,.75))
    bc=PK('#a9bfe8','#f1f5f9'); dk=PK('#5f78b0','#a9b8c9')
    for x in(566,650): 
        for d in(-1.7,1.7): rect(x+d-.6,60,1.2,25,bc); rect(x+d+.2,60,.4,25,dk)
        for y in(62,68,74): rect(x-2,y,4,1.1,bc)
    cab=lambda x:61+16.5*(1-((x-608)/42)**2) if 566<=x<=650 else 61+17*min(1,abs(x-(566 if x<566 else 650))/38)
    c.move_to(526,78.5); [c.line_to(x,cab(x)) for x in range(528,691,2)]; c.set_line_width(.8); c.set_source_rgb(*bc); c.stroke()
    for x in range(530,688,4): line([(x,cab(x)),(x,79)],.25,bc,.9)
    rect(518,78.6,180,1.7,bc); rect(518,80,180,.6,dk)
    if not DAY: [ (c.arc(x,78,.55,0,7),c.set_source_rgb(1,.87,.55),c.fill()) for x in range(522,697,7) ]
    # a wheel on the waterfront
    wx,wy=498,71.5
    if not DAY: c.arc(wx,wy,16,0,7); g=C.RadialGradient(wx,wy,2,wx,wy,17); g.add_color_stop_rgba(0,.6,.75,1,.4); g.add_color_stop_rgba(1,.6,.75,1,0); c.set_source(g); c.fill()
    line([(wx-7,88),(wx,wy),(wx+7,88)],1.2,PK('#6d8fc6','#f3f6fa'))
    for k in range(16): a=k*math.pi/8; line([(wx,wy),(wx+12*math.cos(a),wy+12*math.sin(a))],.3,PK('#7fb0f5','#ffffff'),.9)
    for R_,w_ in((12,.9),(10.4,.35)): c.arc(wx,wy,R_,0,7); c.set_line_width(w_); c.set_source_rgb(*PK('#a9cdff','#ffffff')); c.stroke()
    for k in range(16): a=k*math.pi/8; x,y=wx+12.6*math.cos(a),wy+12.6*math.sin(a); rect(x-.9,y-.5,1.8,1.7,rgb(['#ff6b7d','#ffd23d','#59e08a','#4fb0ff'][k%4]))
    # trees along the promenade behind the low end stand, with lamps between them
    for x in range(338,752,6):
        cx,cy,R_=x+r.uniform(-2,2),88.4+r.uniform(-.8,1),r.uniform(2.4,4.2); c.arc(cx,cy,R_,0,7); c.set_source_rgb(*PK(r.choice(['#0f3327','#123b2b','#0d2c25']),r.choice(['#3f7d45','#4d8a4a','#35703e']))); c.fill(); c.arc(cx-R_*.3,cy-R_*.3,R_*.55,0,7); c.set_source_rgba(*PK('#1c5040','#7ab866'),.8); c.fill()
    for x in range(346,748,23): line([(x,88),(x,81.5)],.4,PK('#8fa6d6','#3d4a5c')); c.arc(x,81,.8,0,7); c.set_source_rgb(*PK('#ffe6a8','#f6f9fc')); c.fill()
    for x in (404,684): bank(x,15,7,3,pole=90)
    # two tall grandstands, cut away towards the open end
    for s in (1,-1):
        X=lambda x:544+(x-544)*s
        region([(X(-20),-5),(X(338),-5),(X(338),upT(338)-6),(X(362),clubT(362)),(X(372),lowT(372)+1),(X(-20),140)])
        deck(ribT,upT,17,2.4,*((1.02,.74) if DAY else (1.0,.5)),3 if s>0 else 4); tunnels(ribT,upT,.12,.30,0,2.6); tunnels(ribT,upT,.56,.74,34,2.4); shade(upT,ribT,[(0,.30),(.4,.06),(1,0)])
        rim=lambda x:upT(x)-3.4; band(rim,lambda x:upT(x)+.4,PK('#1a2f5c','#c3ccd9')); curve(rim,.7,PK('#a9cdff','#ffffff'),.95); c.restore()
        # the cut end: stepped concrete under the deck
        e=[(X(338),upT(338)-3.6),(X(362),clubT(362)),(X(372),lowT(372)+1),(X(384),lowT(384)+1),(X(374),clubT(374)),(X(350),upT(350)-3.6)]; c.move_to(*e[0]); [c.line_to(*p) for p in e[1:]]; c.close_path(); c.set_source_rgb(*PK('#0f1f45','#9aa6b7')); c.fill(); line([e[0],e[1],e[2]],.8,PK('#7fb0f5','#ffffff'),.85); line([e[5],e[4],e[3]],.6,PK('#3f63a8','#7c899c'),.9)
        for k in range(1,9): a=k/9; p=(e[0][0]+(e[1][0]-e[0][0])*a,e[0][1]+(e[1][1]-e[0][1])*a); line([p,(p[0]+12*s,p[1])],.4,PK('#3f63a8','#7c899c'),.8)
        region([(X(-20),-5),(X(362),-5),(X(374),lowT(372)+1),(X(-20),140)]); glass(clubT,lowT,9.4,11 if s>0 else 12); band(ribT,clubT,PK('#050b1c','#1b2536')); curve(ribT,.5,PK('#9cc4ff','#ffffff'),.8,-.2); c.restore()
    deck(wall,lowT,12,2.75,*((1.08,.76) if DAY else (1.18,.62)),5); tunnels(wall,lowT,.42,.68,0,3.0); region([(-20,0),(362,0),(376,140),(-20,140)]); shade(lowT,wall,[(0,.6),(.22,.28),(.6,.03),(1,0)]); c.restore(); region([(1108,0),(726,0),(712,140),(1108,140)]); shade(lowT,wall,[(0,.6),(.22,.28),(.6,.03),(1,0)]); c.restore()
    curve(lowT,1.5,PK('#244783','#d4dbe6'),1,-.4); curve(lowT,.4,rgb('#a9cdff'),.85,-1.1)
    for x in range(384,706,5): line([(x,lowT(x)-.6),(x,lowT(x)-3)],.25,(.8,.9,1),.7)
    for x in (92,208,316,772,880,996): bank(x,9 if x in(92,996) else 11 if x in(208,880) else 13,7,2,pole=upT(x)-3)
elif KIND=='brick':
    deckT=lv(66,55); archB=lv(64,53); top=lv(28,18); r=random.Random(9); BR=PK('#4d2a2c','#b4614a'); BD=PK('#371d24','#8f4636'); ST=PK('#8f8a94','#e8dcc6')
    band(top,deckT,BR)
    for k in range(34):  # courses of brick
        f=mix(top,deckT,k/34); curve(f,.22,BD,.8)
        for x in range(-6+(k%2)*3,W,6): xx=x+r.uniform(-.3,.3); y=f(xx); rect(xx,y,.3,(deckT(xx)-top(xx))/34,BD,.7)
        for _ in range(60): xx=r.uniform(0,W); rect(xx,f(xx)+.1,3,.9,r.choice([(1,.75,.6),(0,0,0)]),.08)
    for q in range(-17,18):  # tall arches, lit from inside, with a small window over each
        x=544+q*34+17; y1=archB(x)-1; y0=mix(top,archB,.40)(x); w=9.5
        def arch(w,y0,y1): c.move_to(x-w,y1); c.line_to(x-w,y0+w*.55); c.curve_to(x-w,y0-w*.25,x+w,y0-w*.25,x+w,y0+w*.55); c.line_to(x+w,y1); c.close_path()
        arch(w+1.7,y0-1.5,y1); c.set_source_rgb(*ST); c.fill(); arch(w,y0,y1); g=C.LinearGradient(0,y0,0,y1)
        for t,n,d in ((0,'#ffe2a0','#5a5f70'),(.45,'#d99a4a','#4a5060'),(1,'#5b3524','#353b4a')): g.add_color_stop_rgb(t,*PK(n,d))
        c.set_source(g); c.fill()
        for d in (-w*.36,w*.36): line([(x+d,y0+1),(x+d,y1)],.5,BD,.9)
        line([(x-w,y0+w*.7),(x+w,y0+w*.7)],.5,BD,.9)
        for _ in range(r.randint(2,4)): px=x+r.uniform(-w+1.5,w-1.5); c.arc(px,y1-4.4,.75,0,7); c.rectangle(px-1,y1-3.7,2,3.7); c.set_source_rgba(.07,.05,.08,.9); c.fill()
        yw=mix(top,archB,.15)(x); rect(x-3.4,yw-.7,6.8,4.9,ST); rect(x-2.6,yw,5.2,3.6,PK('#ffd98a','#5f6f86')); rect(x-.25,yw,.5,3.6,BD)
        xp=544+q*34; rect(xp-1.8,top(xp),3.6,archB(xp)-top(xp),ST,.92); rect(xp-1.8,top(xp),1,archB(xp)-top(xp),(1,1,1),.25); rect(xp-2.8,archB(xp)-2.4,5.6,2.4,ST); rect(xp-2.8,top(xp)+2.4,5.6,1.6,ST)
    band(lambda x:top(x)-2.2,lambda x:top(x)+2.6,ST); curve(top,.5,BD,.7,2.4); curve(top,.9,PK('#d9d2dc','#fff8ea'),.95,-2)
    for x in range(-2,W,9): rect(x,top(x)-4.4,5,2.6,ST)
    for x in (68,204,340,476,612,748,884,1020): line([(x,top(x)-4),(x,top(x)-15)],.7,PK('#c9d3e4','#f3f6fa'))
    band(archB,deckT,PK('#0c1020','#4d5566')); deck(wall,deckT,22,2.7,*((1.08,.74) if DAY else (1.15,.56)),5); tunnels(wall,deckT,.58,.74,0,2.8); tunnels(wall,deckT,.22,.38,34,3.0); shade(deckT,wall,[(0,.55),(.14,.22),(.4,.02),(1,0)])
    curve(deckT,1.4,ST,1,-.2)
    for x in (136,272,408,544,680,816,952): bank(x,lv(9.5,6.5)(x),6,2,pole=top(x)-2)
else:
    lowT=lv(94,84); clubT=lv(86,75); upB=lv(82,70.5); upT=lv(56,41); back=lv(47,31); r=random.Random(13)
    peak=lambda x:lv(36,20)(x)-19*(1-abs(math.sin(math.pi*(x-544)/136)))**1.7
    # tent roof first, seen from outside, then its lit underside and the deck beneath
    g=C.LinearGradient(0,6,0,48); [g.add_color_stop_rgb(t,*PK(n,d)) for t,n,d in ((0,'#dcecff','#ffffff'),(.5,'#8fb4ea','#e9eff6'),(1,'#4a72b8','#bccadb'))]; band(peak,back,g,step=2)
    for q in range(-4,5):
        xm=544+q*136
        for k in range(-8,9):
            xe=xm+k*8.5; c.move_to(xm,peak(xm)+1); c.curve_to(xm+k*1.2,peak(xm)+13,xe,back(xe)-10,xe,back(xe)); c.set_line_width(.35 if k else .1); c.set_source_rgba(*PK('#e6f1ff','#8fa3ba'),.55); c.stroke()
        for s in (-1,1): c.move_to(xm+s*68,back(xm+s*68)); c.line_to(xm+s*68,peak(xm+s*67.9)); c.set_line_width(1.1); c.set_source_rgba(*PK('#1b3568','#8294ab'),.8); c.stroke()
    curve_=lambda f,w,col,a=1:(c.move_to(-9,f(-9)),[c.line_to(x,f(x)) for x in range(-7,W+9,2)],c.set_line_width(w),c.set_source_rgba(*col,a),c.stroke())
    curve_(peak,1.3,PK('#f4f9ff','#ffffff'))
    band(back,upT,PK('#0a1a3c','#54637a'))
    for x in range(0,W,11): rect(x,back(x)+1.4,9.4,upT(x)-back(x)-2,PK(r.choice(['#ffdf9c','#b98a4c','#3b4f7c','#e9c27c']),r.choice(['#9fc3de','#86aecd','#b6d2e6'])),.75)
    deck(upB,upT,11,2.35,*((1.0,.74) if DAY else (.98,.55)),3); tunnels(upB,upT,.2,.5,0,2.6); shade(upT,upB,[(0,.55),(.3,.18),(1,0)])
    band(lambda x:back(x)-2.2,lambda x:back(x)+1.4,PK('#1c3a72','#dfe6ef')); curve_(lambda x:back(x)-2.2,.6,PK('#cfe4ff','#ffffff'))
    band(upB,clubT,PK('#050b1c','#1b2536')); glass(clubT,lowT,7.2,21,.7); curve(upB,.5,PK('#9cc4ff','#ffffff'),.85,-.2)
    for x in range(0,W,5): line([(x,upB(x)),(x,upB(x)-2)],.2,(.75,.88,1),.6)
    deck(wall,lowT,11,2.75,*((1.08,.76) if DAY else (1.18,.66)),5); tunnels(wall,lowT,.42,.7,0,3.0); shade(lowT,wall,[(0,.6),(.24,.26),(.6,.03),(1,0)]); curve(lowT,1.5,PK('#244783','#d4dbe6'),1,-.4); curve(lowT,.4,rgb('#a9cdff'),.85,-1.1)
    for q in range(-4,5):  # masts, stays and slim columns
        x=544+q*136; t=peak(x); line([(x,t+3),(x,t-6.5)],1.7,PK('#dfeaff','#f6f9fc')); c.arc(x,t-7,1.3,0,7); c.set_source_rgb(*PK('#ff6b7d','#d9534f')); c.fill()
        for s in (-1,1): line([(x,t-5.5),(x+s*62,peak(x+s*62)+.5)],.4,PK('#cfe4ff','#8294ab'),.85)
        for s in (-1,1): xx=x+s*68; line([(xx,back(xx)),(xx,upB(xx)-1)],1.5,PK('#4a68a4','#c3ccd9'),.95)
    for q in range(-4,4): x=544+68+q*136; bank(x,back(x)-1.4,7,2)
field_side(); sys.argv=[sys.argv[0],sys.argv[1]+'/'+KIND+'-',sys.argv[2]]; tail=src[j:].replace("{sys.argv[1]}/{n}","{sys.argv[1]}{n}"); exec(tail)
