# Draws the default stadium's stands (everything above the field), once by night and once by day. The sky is left clear: the page draws it.
# usage: python3 draw.py <folder> <night|day>. Original artwork, no logos.
import cairocffi as C, random, math, numpy as np, cv2, sys
S=4; W,H=1088,132; R=random.Random(7)
DAY=sys.argv[2]=='day'; AM=(1.02,1.0,.96) if DAY else (.55,.72,1.05); PK=lambda n,d:rgb(d if DAY else n)
sf=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S); c=C.Context(sf); c.scale(S,S)
U=lambda x:abs((x-544)/544)**2.1
def lv(ce,ed): return lambda x:ce-(ce-ed)*U(x)
wall=lv(120,118.5); lowT=lv(89,77); clubT=lv(80,65.5); ribT=lv(76,60.5); upT=lv(49,24); rofT=lv(38,10)
fan=lambda x,k:544+(x-544)*(1+.055*k)      # sections lean outwards as they climb
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def band(top,bot,col,a=1,step=8):
    c.move_to(-9,top(-9)); [c.line_to(x,top(x)) for x in range(0,W+17,step)]; [c.line_to(x,bot(x)) for x in range(W+16,-17,-step)]; c.close_path()
    if isinstance(col,C.Pattern): c.set_source(col)
    else: c.set_source_rgba(*col,a)
    c.fill()
def curve(f,w,col,a=1,off=0):
    c.move_to(-9,f(-9)+off); [c.line_to(x,f(x)+off) for x in range(0,W+17,8)]; c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
mix=lambda f,g,t:(lambda x:f(x)+(g(x)-f(x))*t)
# decks: concrete, stepped rows, then the people in them
CL=['#e9eef7','#c9d3e4','#8fa3c6','#5f7fb8','#35589b','#27406f','#b9543f','#d7a24a','#4c9c8a','#7d5a9e','#1d2b4c','#dfe6f2']; SK=['#f0c8a4','#d9a27a','#a9714c','#7a4c31','#f3d6ba']
def deck(bot,top,rows,size,lit0,lit1,seed):
    r=random.Random(seed); band(top,bot,PK('#0b1d49','#8794a8'))
    for i in range(rows):
        a,b=i/rows,(i+1)/rows; lo,hi=mix(bot,top,a),mix(bot,top,b); L=lit0+(lit1-lit0)*a
        band(hi,lo,(.36*L+.14,.40*L+.15,.47*L+.17) if DAY else (.05*L+.02,.12*L+.045,.30*L+.10)); curve(lo,.34,(1,1,1) if DAY else (.5,.68,1),.20*L+.04)
        sz=size*(1-.2*a); x=-6+r.random()*sz
        while x<W+8:
            xx=fan(x,a); ax=(x-544)%68; gate=abs(ax-34)<1.6*(1-.1*a)+.9
            if not gate and r.random()<.93:
                y=lo(xx)-sz*.18; k=L*r.uniform(.62,1.08); cl=rgb(r.choice(CL)); sk=rgb(r.choice(SK)); am=AM
                up=r.random()<.1
                c.set_source_rgb(*[min(1,v*k*m) for v,m in zip(cl,am)]); c.arc(xx,y,sz*.44,math.pi,0); c.close_path(); c.fill()
                if up: c.set_source_rgb(*[min(1,v*k*m) for v,m in zip(sk,am)]); c.set_line_width(sz*.16); c.move_to(xx-sz*.36,y-sz*.2); c.line_to(xx-sz*.44,y-sz*.95); c.move_to(xx+sz*.36,y-sz*.2); c.line_to(xx+sz*.44,y-sz*.95); c.stroke()
                c.set_source_rgb(*[min(1,v*k*m) for v,m in zip(sk,am)]); c.arc(xx,y-sz*.55,sz*.25,0,7); c.fill()
            x+=sz*r.uniform(.94,1.06)
    # stairs with handrails between the sections
    for q in range(-9,10):
        x0=544+q*68+34
        for s in (-1,1):
            c.move_to(fan(x0+s*1.9,0),bot(fan(x0,0))); c.line_to(fan(x0+s*1.7,1),top(fan(x0,1))); c.set_line_width(.35); c.set_source_rgba(.68,.82,1,.5); c.stroke()
        for i in range(rows*2):
            t=i/(rows*2); xx=fan(x0,t); y=mix(bot,top,t)(xx); c.move_to(xx-1.5,y); c.line_to(xx+1.5,y); c.set_line_width(.3); c.set_source_rgba(.62,.77,1,.42); c.stroke()
def tunnels(bot,top,t0,t1,off,w):
    for q in range(-8,9):
        x=fan(544+q*68+off,.4); 
        if not -20<x<W+20: continue
        y0,y1=mix(bot,top,t0)(x),mix(bot,top,t1)(x); c.rectangle(x-w-1,y1-1,2*w+2,y0-y1+1); c.set_source_rgb(*PK('#2c4f92','#c3ccd9')); c.fill()
        g=C.LinearGradient(0,y1,0,y0); g.add_color_stop_rgb(0,*rgb('#ffe6b0')); g.add_color_stop_rgb(.35,*rgb('#8a6a3c')); g.add_color_stop_rgb(1,*rgb('#0a1126')); c.rectangle(x-w,y1,2*w,y0-y1); c.set_source(g); c.fill()
        c.move_to(x-w-1.4,y0); c.line_to(x-w-1.4,y1-1.4); c.line_to(x+w+1.4,y1-1.4); c.line_to(x+w+1.4,y0); c.set_line_width(.5); c.set_source_rgba(.75,.87,1,.75); c.stroke()
def shade(top,bot,stops):
    for i in range(24):
        a,b=i/24,(i+1)/24; al=np.interp((a+b)/2,[s[0] for s in stops],[s[1] for s in stops]); band(mix(top,bot,a),mix(top,bot,b+.004),(.06,.09,.16) if DAY else (.005,.02,.08),float(al)*(.8 if DAY else 1),16)
# upper deck
deck(ribT,upT,11,2.35,*((1.02,.78) if DAY else (.98,.5)),3); tunnels(ribT,upT,.16,.44,0,2.6); shade(upT,ribT,[(0,.62),(.3,.2),(1,0)])
# lower bowl, in the shadow of the overhang at the back and floodlit at the front
deck(wall,lowT,12,2.75,*((1.08,.72) if DAY else (1.18,.62)),5); tunnels(wall,lowT,.42,.68,0,3.0); shade(lowT,wall,[(0,.72),(.22,.34),(.6,.04),(1,0)])
# suites: warm glass boxes with people in them, columns between
band(clubT,lowT,PK('#081331','#4a586e')); r=random.Random(11); x=-4
while x<W+4:
    w=9.4; m=x+w/2; a,b=clubT(m)+1.5,lowT(m)-1.5; on=r.random(); k=(.45+.55*on)*(.62 if DAY else 1); g=C.LinearGradient(0,a,0,b); g.add_color_stop_rgb(0,1*k,.86*k,.58*k); g.add_color_stop_rgb(1,.55*k,.40*k,.25*k)
    s=(clubT(x+w)-clubT(x)); c.move_to(x+.5,a-s/2); c.line_to(x+w-.5,a+s/2); c.line_to(x+w-.5,b+s/2); c.line_to(x+.5,b-s/2); c.close_path(); c.set_source(g if on>.12 else C.SolidPattern(*((.40,.55,.70) if DAY else (.10,.17,.33)))); c.fill()
    for _ in range(r.randint(1,3)):
        px=x+r.uniform(1.6,w-1.6); c.arc(px,b-1.9,.62,0,7); c.rectangle(px-.85,b-1.4,1.7,1.7); c.set_source_rgba(.05,.06,.12,.85); c.fill()
    c.move_to(x+w/2,a); c.line_to(x+w/2,b); c.set_line_width(.22); c.set_source_rgba(.05,.08,.18,.8); c.stroke(); x+=w
curve(lowT,1.5,PK('#244783','#d4dbe6'),1,-.4); curve(lowT,.4,rgb('#a9cdff'),.85,-1.1); curve(clubT,1.2,PK('#16305f','#c2cbd8'),1,.5)
# ribbon board housing; the lit strip itself is drawn on the page in team colors
band(ribT,clubT,PK('#050b1c','#1b2536')); curve(ribT,.5,rgb('#9cc4ff'),.8,-.2)
# railing at the front of the upper deck
for x in range(0,W,5): c.move_to(x,ribT(x)); c.line_to(x,ribT(x)-2.1)
c.set_line_width(.2); c.set_source_rgba(.7,.85,1,.5); c.stroke(); curve(ribT,.3,(.75,.88,1),.7,-2.1)
# concourse behind the top row, then the roof: lit underside, trusses, fascia
band(lv(45,18.5),upT,PK('#091736','#3c4a60'))
for i,x in enumerate(range(6,W,17)): c.rectangle(x,mix(upT,lv(45,18.5),.8)(x),9,2.2); c.set_source_rgba(1,.85,.55,.5 if i%4 else .15); c.fill()
und=lv(45,18.5)
band(rofT,und,PK('#122b60','#7f90a8'))
for i in range(-46,47):
    x0=544+i*12; x1=x0+12; xm=x0+6; f=lambda x:fan(x,.5); c.move_to(f(x0),und(f(x0))); c.line_to(f(xm),rofT(f(xm))+2.2); c.line_to(f(x1),und(f(x1)))
c.set_line_width(.5); c.set_source_rgba(*((1,1,1,.8) if DAY else (.56,.74,1,.7))); c.stroke()
curve(und,.8,PK('#7fb0f5','#dfe6ef'),.9); curve(rofT,2.6,PK('#dfeaff','#ffffff'),.95,1); curve(rofT,1.1,PK('#6d8fc6','#9dabc0'),1,2.4)
# main columns carrying the roof
for q in range(-7,8):
    x=544+q*136/1.7 if 0 else 544+q*68; x=fan(x,1.1)
    c.move_to(x,und(x)); c.line_to(544+(x-544)*.985,ribT(x)-1); c.set_line_width(1.1); c.set_source_rgba(*((.62,.68,.77,.95) if DAY else (.30,.44,.72,.75))); c.stroke(); c.move_to(x-.35,und(x)); c.line_to(544+(x-544)*.985-.35,ribT(x)-1); c.set_line_width(.3); c.set_source_rgba(.75,.88,1,.7); c.stroke()
# banks of floodlights standing on the roof
for x in (78,196,318,430,544,658,770,892,1010):
    y=rofT(x)-7.6; s=(rofT(x+4)-rofT(x-4))/8; c.save(); c.translate(x,y); c.rotate(math.atan(s))
    for d in(-9,9): c.move_to(d,3.4); c.line_to(d*.8,8.4)
    c.move_to(-9,3.4); c.line_to(9,8); c.move_to(9,3.4); c.line_to(-9,8); c.set_line_width(.6); c.set_source_rgb(*PK('#5f7fb4','#66748a')); c.stroke()
    c.rectangle(-14,-4,28,8); c.set_source_rgb(*PK('#13264d','#3b485d')); c.fill()
    for a in range(7):
        for b in range(2): c.arc(-11.4+a*3.8,-1.9+b*3.8,1.45,0,7); c.set_source_rgb(*((.80,.86,.92) if DAY else (.97,.99,1))); c.fill()
    c.restore()
# padded wall round the field, with people on the sideline in front of it
band(wall,lambda x:132,PK('#0a1838','#33517f')); curve(wall,.9,PK('#b9d3ff','#ffffff'),.9)
for x in range(0,W,22): c.move_to(x,wall(x)+.6); c.line_to(x,131)
c.set_line_width(.3); c.set_source_rgba(.5,.65,.95,.45); c.stroke()
r=random.Random(21)
for i in range(190):
    x=r.uniform(120,968); h=r.uniform(6.2,7.6); y=131.5; col=rgb(r.choice(['#dfe7f4','#9fb2d3','#3d5a93','#22365f','#c6d3e8'])); c.set_source_rgba(.02,.04,.08,.5); c.rectangle(x-1,y-.4,3.4,.8); c.fill()
    c.set_source_rgb(*rgb('#141d33')); c.rectangle(x-.85,y-h*.45,.7,h*.45); c.rectangle(x+.15,y-h*.45,.7,h*.45); c.fill(); c.set_source_rgb(*[v*.85 for v in col]); c.rectangle(x-1.15,y-h*.84,2.3,h*.42); c.fill(); c.set_source_rgb(*rgb(r.choice(SK))); c.arc(x,y-h*.93,.72,0,7); c.fill()
a=np.frombuffer(sf.get_data(),np.uint8).reshape(H*S,W*S,4).copy(); a=cv2.GaussianBlur(a,(0,0),.6)
out=cv2.resize(a,(W*5//2,H*5//2),interpolation=cv2.INTER_AREA); al=out[:,:,3:4]; col=out[:,:,:3]
if not DAY:  # light spilling from the banks and the pitch
    q=cv2.resize(col,(W//2,H//2),interpolation=cv2.INTER_AREA); glow=cv2.resize(cv2.GaussianBlur(cv2.subtract(q,(120,120,120,0)),(0,0),7),(col.shape[1],col.shape[0]),interpolation=cv2.INTER_CUBIC); col=cv2.addWeighted(col,1,glow,.55,0)
f=np.maximum(al.astype(np.float32)/255,1/255); un=np.clip(col/f,0,255).astype(np.uint8); un[al[:,:,0]==0]=0; out=np.dstack([un,al]); n=sys.argv[2]
cv2.imwrite(f'{sys.argv[1]}/{n}.png',out); cv2.imwrite(f'{sys.argv[1]}/{n}.webp',out,[cv2.IMWRITE_WEBP_QUALITY,70])
