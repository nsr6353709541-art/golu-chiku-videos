import cairo, math, random, sys, subprocess, os
W,H,FPS=1080,1920,30
OUT='#3b2433'
def hx(s): s=s.lstrip('#'); return [int(s[i:i+2],16)/255 for i in (0,2,4)]
def cl(x,a=0,b=1): return max(a,min(b,x))
def ss(x): x=cl(x); return x*x*(3-2*x)
def lerp(a,b,u): return a+(b-a)*u
def kf(t,*k):
    if t<=k[0][0]: return k[0][1]
    for (a,va),(b,vb) in zip(k,k[1:]):
        if t<b: return lerp(va,vb,ss((t-a)/(b-a)))
    return k[-1][1]
def back(u):
    u=cl(u); s=1.9; u-=1; return 1+(s+1)*u**3+s*u*u
def bump(t,a,b): return math.sin(math.pi*cl((t-a)/(b-a)))
def rgb(c,h,a=1): c.set_source_rgba(*hx(h),a)
def fs(c,f,lw=7,o=OUT):
    rgb(c,f)
    if lw: c.fill_preserve(); rgb(c,o); c.set_line_width(lw); c.stroke()
    else: c.fill()
def el(c,x,y,rx,ry,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(rx,.01),max(ry,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.close_path(); c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def bez(p,u):
    v=1-u; return tuple(v**3*a+3*v*v*u*b+3*v*u*u*d+u**3*e for a,b,d,e in zip(*p))
def tube(c,p,wf,fill,lw=7,n=30):
    P=[bez(p,i/n) for i in range(n+1)]; L=[];R=[]
    for i,(x,y) in enumerate(P):
        a=P[max(i-1,0)];b=P[min(i+1,n)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        w=wf(i/n); L.append((x-dy/d*w,y+dx/d*w)); R.append((x+dy/d*w,y-dx/d*w))
    c.new_path(); c.move_to(*L[0])
    for q in L[1:]: c.line_to(*q)
    ang=math.atan2(L[-1][1]-P[-1][1],L[-1][0]-P[-1][0]); c.arc_negative(*P[-1],wf(1),ang,ang-math.pi)
    for q in R[::-1]: c.line_to(*q)
    c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c,fill,lw)
    return P,L,R
def limb(c,x0,y0,x1,y1,w,f,bend=0,lw=7):
    mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; d=math.hypot(dx,dy) or 1
    qx,qy=mx-dy/d*bend,my+dx/d*bend
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww,col in((w+2*lw,OUT),(w,f)):
        c.new_path(); c.move_to(x0,y0); c.curve_to(qx,qy,qx,qy,x1,y1); rgb(c,col); c.set_line_width(ww); c.stroke()
def text(c,s,x,y,size,f='#ffffff',o=OUT,rot=0,sc=1,lw=.2):
    if sc<=0.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc)
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e=c.text_extents(s); c.new_path(); c.move_to(-e.width/2-e.x_bearing,size*.35); c.text_path(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); rgb(c,o); c.set_line_width(size*lw); c.stroke_preserve()
    rgb(c,f); c.fill_preserve(); c.set_line_width(size*.035); c.stroke(); c.restore()
def star(c,x,y,r,f='#fff6b0',rot=0,n=4,inner=.32):
    if r<=.5: return
    c.new_path()
    for i in range(2*n):
        a=rot+i*math.pi/n; q=r if i%2==0 else r*inner; c.line_to(x+q*math.sin(a),y-q*math.cos(a))
    c.close_path(); rgb(c,f); c.fill()
def heart(c,x,y,r,f='#ff4f79',lw=5):
    c.new_path(); c.move_to(x,y+r); c.curve_to(x-1.7*r,y-.1*r,x-.8*r,y-1.3*r,x,y-.4*r); c.curve_to(x+.8*r,y-1.3*r,x+1.7*r,y-.1*r,x,y+r); c.close_path(); fs(c,f,lw)

# ---------- props
random.seed(4)
BOON=[(random.uniform(-1,1),random.uniform(-1,1),random.uniform(.07,.13),random.choice(['#ffd75e','#ff9d1c','#ffc23a','#f07d10'])) for _ in range(120)]
def laddoo(c,x,y,r=54,half=0,rot=0,bite=0):
    c.save(); c.translate(x,y); c.rotate(rot)
    if half:
        c.rectangle(-r*2 if half<0 else 0,-2*r,2*r,4*r); c.clip()
    c.new_path(); c.arc(0,0,r,0,2*math.pi); fs(c,'#ffb02e',7)
    c.save(); c.arc(0,0,r-3,0,2*math.pi); c.clip()
    for a,b,q,f in BOON: el(c,a*r,b*r,q*r,q*r); rgb(c,f); c.fill()
    el(c,r*.25,r*.4,r*1.05,r*.9); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.new_path(); el(c,-r*.35,-r*.42,r*.28,r*.17,-.6); rgb(c,'#fff3c4',.75); c.fill(); c.restore()
    el(c,0,-r*.86,r*.13,r*.24,.35); fs(c,'#fff0d0',4)
    c.restore()
    if half:
        c.save(); c.translate(x,y); c.rotate(rot); el(c,0,0,r*.2,r); fs(c,'#ffd062',7); 
        for a,b,q,f in BOON[:16]: el(c,a*r*.12,b*r*.8,q*r*.7,q*r*.7); rgb(c,f); c.fill()
        c.restore()
def plate(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); el(c,0,0,112,25); fs(c,'#dfe7ee',6); el(c,0,-3,80,14); rgb(c,'#b9c7d3'); c.fill(); c.restore()
def slipper(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-62,-16,124,30,15); fs(c,'#2f7fd1',6); c.new_path(); c.move_to(-12,-14); c.curve_to(0,-62,44,-54,50,-14); c.close_path(); fs(c,'#ffd23f',6); c.restore()
def cushion(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(-75,-52); c.curve_to(-30,-38,30,-38,75,-52); c.curve_to(60,-15,60,15,75,52); c.curve_to(30,38,-30,38,-75,52); c.curve_to(-60,15,-60,-15,-75,-52); fs(c,'#e8476a',7); star(c,0,0,30,'#ffe08a',0,8,.55); c.restore()
def table(c):
    limb(c,430,1410,410,1570,26,'#a9552b'); limb(c,650,1410,670,1570,26,'#a9552b')
    rr(c,370,1390,340,48,24); fs(c,'#8c4322',7); el(c,540,1392,180,42); fs(c,'#cf7440',7); el(c,540,1388,150,28); rgb(c,'#dc8a55'); c.fill()
def fan(c,ang):
    c.rectangle(530,40,20,150); fs(c,'#efe6d8',6)
    for i in range(3):
        a=ang+i*2*math.pi/3; dx,dy=math.cos(a),math.sin(a)*.2
        c.new_path(); c.move_to(540+dx*50-dy*60,205+dy*50+10); c.line_to(540+dx*330-dy*150,205+dy*330+18); c.line_to(540+dx*330+dy*150,205+dy*330-18); c.line_to(540+dx*50+dy*60,205+dy*50-10); c.close_path(); fs(c,'#8fd0c8',6)
    el(c,540,205,64,36); fs(c,'#f7efe2',7); el(c,540,222,24,14); fs(c,'#ffcf4a',5)
def box(c,cloth,t):  # cabinet top y=980
    x=800
    rr(c,x-105,900,210,80,10); fs(c,'#d9365e',7)
    c.rectangle(x-105,928,210,16); rgb(c,'#ffd23f'); c.fill()
    for i,(dx,dy) in enumerate([(-70,0),(-24,2),(24,2),(70,0),(-47,-38),(0,-40),(47,-38),(-24,-76),(24,-76),(0,-108)]): laddoo(c,x+dx,890+dy,28)
    rr(c,x-112,896,224,34,10); fs(c,'#ef5579',7)
    if cloth<1:
        c.save(); c.translate(cloth*230,cloth*cloth*620); c.rotate(cloth*1.2)
        # rotate about box
        c.new_path(); w=6*math.sin(t*3)
        c.move_to(x-128,988); c.curve_to(x-120,900,x-60,770,x,752); c.curve_to(x+60,770,x+120,900,x+128,988)
        for k in range(4): c.curve_to(x+128-k*64-16,1006+w,x+128-k*64-48,1006-w,x+64-k*64,988)
        c.close_path(); fs(c,'#7c5cc4',7)
        for a,b in((-50,880),(10,820),(55,900),(-5,930),(-80,950),(85,955)): star(c,x+a,b,15,'#f7d774',.3,5,.5)
        c.restore()
def cabinet(c):
    c.rectangle(660,1000,22,230); c.rectangle(918,1000,22,230); fs(c,'#7a3d22',6)
    rr(c,640,976,320,235,14); fs(c,'#a7592f',7)
    for x in(660,806): rr(c,x,1010,134,180,10); fs(c,'#c07040',6)
    for x in(780,820): el(c,x,1100,9,9); fs(c,'#ffd23f',4)
def room(c,t,wind=0,shake=0,win=1):
    g=cairo.LinearGradient(0,0,0,1230); g.add_color_stop_rgb(0,*hx('#ffc98a')); g.add_color_stop_rgb(1,*hx('#ffe3b0')); c.rectangle(-300,-500,1700,1740); c.set_source(g); c.fill()
    for i in range(-4,17): 
        c.rectangle(i*96,-500,40,1740); rgb(c,'#ffb877',.35); c.fill()
    c.rectangle(-300,-500,1700,545); fs(c,'#fff3dc',7); c.rectangle(-300,45,1700,26); fs(c,'#f3cf9a',6)
    # bunting of marigold
    for i in range(17):
        x=-60+i*75; y=78+34*math.sin((i%4)/4*math.pi)+shake*random.uniform(-3,3); el(c,x,y+22,24,22); fs(c,['#ff9a1f','#ffd02e'][i%2],5)
    # window
    rr(c,120,400,300,430,16); fs(c,'#8c4a28',7); c.rectangle(144,424,252,382); c.save(); c.clip_preserve(); rgb(c,'#8fdcff'); c.fill()
    el(c,320,500,44,44); rgb(c,'#fff2a0'); c.fill()
    for a,b in((190+(t*6)%60,560),(330,640)): 
        for k in(-28,0,28): el(c,a+k,b,30,22-abs(k)*.2); rgb(c,'#fff'  if 0 else '#ffffff'); c.fill()
    el(c,190,840,130,120); rgb(c,'#6cc46a'); c.fill(); el(c,360,850,120,100); rgb(c,'#57b35c'); c.fill(); c.restore()
    c.rectangle(262,424,14,382); rgb(c,'#8c4a28'); c.fill(); c.rectangle(144,606,252,14); c.fill()
    # curtains
    for side,x0 in((0,86),(1,372)):
        sw=5*math.sin(t*1.7+side); fl=wind*(250+30*math.sin(t*17+side)); up=wind*150
        c.new_path(); c.move_to(x0,382); c.line_to(x0+86,382); c.curve_to(x0+92+sw,560,x0+90+fl*.5,700-up*.3,x0+100+fl+sw,870-up)
        c.curve_to(x0+60+fl,895-up+wind*30*math.sin(t*23),x0+30+fl*.95,860-up*.7,x0-14+fl*.8+sw,875-up*.5); c.curve_to(x0+fl*.4,700,x0+4,560,x0,382); c.close_path(); fs(c,'#2fa79b',7)
        for q in(.33,.66):
            c.new_path(); c.move_to(x0+86*q,390); c.curve_to(x0+90*q,560,x0+90*q+fl*.45,700-up*.2,x0-10+110*q+fl*.9,850-up*.8); rgb(c,'#1f7f78'); c.set_line_width(5); c.stroke()
    rr(c,60,366,430,20,10); fs(c,'#ffcf4a',6)
    # picture
    c.save(); c.translate(800,440); c.rotate(shake*.12*math.sin(t*31)+wind*.18*math.sin(t*14)); rr(c,-105,0,210,240,12); fs(c,'#d98b2b',7); c.rectangle(-82,24,164,192); fs(c,'#bfe9d2',5)
    el(c,0,180,62,60); rgb(c,'#8fb0dd'); c.fill(); el(c,0,104,46,42); c.fill(); el(c,-50,104,24,30); c.fill(); el(c,50,104,24,30); c.fill(); limb(c,0,112,20,160,14,'#8fb0dd',10,0); el(c,-16,98,6,8); el(c,16,98,6,8); rgb(c,OUT); c.fill()
    c.restore()
    # floor
    c.rectangle(-300,1230,1700,1400); rgb(c,'#e69a64'); c.fill()
    for i in range(-6,14):
        c.move_to(540+(i-4)*150,1230); c.line_to(540+(i-4)*420,2500)
    for y in(1300,1400,1540,1740,2020): c.move_to(-300,y); c.line_to(1400,y)
    rgb(c,'#cf7f4c'); c.set_line_width(5); c.stroke()
    c.rectangle(-300,1206,1700,30); fs(c,'#b9643a',6)
    el(c,540,1600,520,125); fs(c,'#3f77c9',7); el(c,540,1600,450,102); fs(c,'#ffd36a',0); el(c,540,1600,425,94); fs(c,'#e2506c',0)
    for i in range(16):
        a=i*math.pi/8; el(c,540+380*math.cos(a),1600+80*math.sin(a),14,8); rgb(c,'#ffe7a8'); c.fill()

# ---------- faces
def eye(c,x,y,rx,ry,look=(0,0),lid=0,skin='#fff',kind='',pup=.52,brow=None,side=1):
    if kind in('happy','shut'):
        c.new_path(); s=-1 if kind=='happy' else 1
        c.move_to(x-rx*.8,y-s*0+(8 if s<0 else -4)); c.curve_to(x-rx*.4,y+s*ry*.75,x+rx*.4,y+s*ry*.75,x+rx*.8,y+(8 if s<0 else -4)); rgb(c,OUT); c.set_line_width(rx*.24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    elif kind=='squeeze':
        c.new_path(); c.move_to(x-side*-rx*.7*-1,y-ry*.4); c.move_to(x+side*rx*.7,y-ry*.42); c.line_to(x-side*rx*.55,y); c.line_to(x+side*rx*.7,y+ry*.42); rgb(c,OUT); c.set_line_width(rx*.26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    elif kind=='heart': heart(c,x,y,rx*1.05,lw=5)
    else:
        el(c,x,y,rx,ry); fs(c,'#ffffff',6); c.save(); el(c,x,y,rx-2,ry-2); c.clip()
        px,py=x+look[0]*rx*.45,y+look[1]*ry*.42; el(c,px,py,rx*pup,rx*pup*1.15); rgb(c,'#2a1722'); c.fill()
        el(c,px-rx*.17,py-rx*.22,rx*.17,rx*.19); rgb(c,'#ffffff'); c.fill(); el(c,px+rx*.16,py+rx*.2,rx*.08,rx*.08); c.fill()
        if lid>0:
            yy=y-ry+2*ry*lid; c.new_path(); c.rectangle(x-rx*1.3,y-ry*1.5,rx*2.6,yy-y+ry*1.5); rgb(c,skin); c.fill(); c.move_to(x-rx*1.3,yy); c.line_to(x+rx*1.3,yy); rgb(c,OUT); c.set_line_width(7); c.stroke()
        c.restore(); el(c,x,y,rx,ry); rgb(c,OUT); c.set_line_width(6); c.stroke()
    if brow is not None:
        ang,dy=brow; c.save(); c.translate(x,y-ry-14+dy); c.rotate(-side*ang); c.new_path(); c.move_to(-rx*.7,3); c.curve_to(-rx*.3,-8,rx*.3,-8,rx*.7,3); rgb(c,OUT); c.set_line_width(rx*.26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def mouth(c,x,y,w,kind,t=0,o=1):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind=='smile': c.new_path(); c.move_to(x-w,y-w*.2); c.curve_to(x-w*.5,y+w*.55,x+w*.5,y+w*.55,x+w,y-w*.2); rgb(c,OUT); c.set_line_width(7); c.stroke()
    elif kind=='grin': c.new_path(); c.move_to(x-w,y-w*.25); c.curve_to(x-w*.9,y+w*1.1,x+w*.9,y+w*1.1,x+w,y-w*.25); c.close_path(); fs(c,'#8f2440',7); c.save(); c.move_to(x-w,y-w*.25); c.curve_to(x-w*.9,y+w*1.1,x+w*.9,y+w*1.1,x+w,y-w*.25); c.clip(); el(c,x,y+w*.75,w*.5,w*.35); rgb(c,'#ff7d93'); c.fill(); c.restore()
    elif kind=='teeth': rr(c,x-w,y-w*.35,2*w,w*.7,w*.3); fs(c,'#ffffff',7); [ (c.move_to(x+k*w*.5,y-w*.3),c.line_to(x+k*w*.5,y+w*.3)) for k in(-1,0,1)]; c.move_to(x-w*.9,y); c.line_to(x+w*.9,y); rgb(c,OUT); c.set_line_width(4); c.stroke()
    elif kind=='open': el(c,x,y+w*.2,w*.62*(.7+.3*o),w*.85*o); fs(c,'#8f2440',7); el(c,x,y+w*.2+w*.45*o,w*.36,w*.28*o); rgb(c,'#ff7d93'); c.fill()
    elif kind=='flat': c.new_path(); c.move_to(x-w*.6,y); c.line_to(x+w*.6,y); rgb(c,OUT); c.set_line_width(7); c.stroke()
    elif kind=='wob':
        c.new_path()
        for i in range(13): c.line_to(x-w*.8+i*w*1.6/12,y+6*math.sin(i*1.6+t*20))
        rgb(c,OUT); c.set_line_width(7); c.stroke()
    elif kind=='chew':
        q=math.sin(t*16); el(c,x+6*q,y,w*.6,w*(.22+.12*q)); fs(c,'#8f2440',7)

GB,GD,GL='#93a9e8','#7a8fd4','#c9d6ff'
def golu(c,x,y,s=.8,t=0,sq=0,rot=0,look=(0,0),lid=0,ek='',pup=.52,brow=(0,0),mk='smile',mo=1,trunk=None,wt=1.0,bulge=None,tum=0,tw=0,ear=0,hl=None,hr=None,legs=(0,0),hrot=0,hd=0,slip=False,wrap=0,shadow=True):
    c.save(); c.translate(x,y)
    if shadow: el(c,0,4,190*s,26*s); rgb(c,"#5b1f2f",.25); c.fill()
    c.rotate(rot); c.scale(s*(1+sq*.5),s*(1-sq))
    for i,sx in enumerate((-1,1)):
        ly=-legs[i]; limb(c,sx*72,-90,sx*76,ly-34,74,GB); el(c,sx*78,ly-16,56,24); fs(c,GB,7)
        for k in(-24,2,28): el(c,sx*78+k,ly-8,10,9); rgb(c,'#fff4e0'); c.fill()
    br=1+tum*.35
    limb(c,-130,-240,-210,-150,20,GD,20) if False else None
    el(c,tw*.4,-205,160*br,150*(1+tum*.2)); fs(c,GB,8); el(c,tw,-185,112*br,112*(1+tum*.2)); rgb(c,GL); c.fill()
    c.new_path(); c.arc(tw,-150,9,0,math.pi); rgb(c,GD); c.set_line_width(7); c.stroke()
    for sx in(-1,1): limb(c,sx*122*br,-262,sx*(172*br+(18 if ear>.3 else 0)),-178-max(0,ear)*70,42,GB,sx*-14)
    c.translate(0,hd); c.rotate(hrot)
    # ears
    for sx in(-1,1):
        c.save(); c.translate(sx*140,-440); c.rotate(sx*(ear*.5+.12)); el(c,sx*78,6,104,122); fs(c,GB,8); el(c,sx*84,12,70,88); rgb(c,'#ffb3c6'); c.fill(); c.restore()
    c.new_path(); c.move_to(-105,-312); c.curve_to(-50,-262,50,-262,105,-312); c.line_to(112,-280); c.curve_to(50,-228,-50,-228,-112,-280); c.close_path(); fs(c,'#ff8a2b',7)
    c.new_path(); c.move_to(-70,-262); c.line_to(-108,-190); c.line_to(-60,-196); c.line_to(-36,-250); c.close_path(); fs(c,'#ff8a2b',7)
    el(c,0,-440,170,150); fs(c,GB,8)
    for k in(-1,0,1): c.move_to(k*10,-586); c.curve_to(k*14,-620,k*26,-630,k*40,-636+abs(k)*10); 
    rgb(c,OUT); c.set_line_width(8); c.stroke()
    for sx in(-1,1): el(c,sx*112,-385,32,22); rgb(c,'#ff9db4',.8); c.fill()
    for sx in(-1,1): eye(c,sx*66,-462,42,52,look,lid,GB,ek,pup,brow,sx)
    mouth(c,-52 if mk in('smile','flat','wob','chew','teeth') else -46,-342,46,mk,t,mo)
    T=trunk or ((0,-300),(20,-215),(96,-262)); P0=(4,-424)
    def wf(u):
        w=(44-18*u)*wt
        if u>.93: w+=5
        if bulge is not None: w+=26*math.exp(-((u-bulge)/.1)**2)
        return w
    P,L,R=tube(c,(P0,)+T,wf,GB,8)
    el(c,4,-430,43*wt,30); rgb(c,GB); c.fill()
    for i in range(6,28,4): c.move_to(*[lerp(L[i][k],R[i][k],.12) for k in(0,1)]); c.line_to(*[lerp(L[i][k],R[i][k],.6) for k in(0,1)])
    rgb(c,GD); c.set_line_width(6); c.stroke()
    a,b=P[-3],P[-1]; d=math.atan2(b[1]-a[1],b[0]-a[0]); q=wf(1); el(c,b[0]+math.cos(d)*q*.75,b[1]+math.sin(d)*q*.75,q*.3,q*.62,d); rgb(c,'#6b4b86'); c.fill()
    if slip: slipper(c,-6,-598,-.12,1.35)
    c.restore()
def arms_g(c,x,y,s,lh,rh):  # hands in local coords, drawn over the body
    c.save(); c.translate(x,y); c.scale(s,s)
    for sx,h in((-1,lh),(1,rh)):
        if h: limb(c,sx*128,-250,h[0],h[1],46,GB,sx*-18)
    c.restore()
def tr(x,y,s,wx,wy): return ((wx-x)/s,(wy-y)/s)

CB,CD,CL='#e58a3c','#a9561f','#ffe6bd'
def chiku(c,x,y,s=1.05,t=0,sq=0,rot=0,look=(0,0),lid=0,ek='',pup=.55,brow=(0,0),mk='smile',mo=1,hl=(-60,-80),hr=(60,-80),legs=((-30,0),(30,0)),tail=0,shadow=True,face=1,hold=None,tstretch=None):
    c.save(); c.translate(x,y)
    if shadow: el(c,0,2,85*s,15*s); rgb(c,'#5b1f2f',.25); c.fill()
    c.translate(0,-120*s); c.rotate(rot); c.translate(0,120*s); c.scale(s*(1+sq*.5)*face,s*(1-sq))
    sw=tail+8*math.sin(t*3.2)
    p=tstretch or ((30,-50),(185,-10),(215+sw,-190),(128+sw,-290))
    P,L,R=tube(c,p,lambda u:18+52*math.sin(math.pi*min(1,.12+u*.72))**.8,CB,7)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k,ww in((0,16),): 
        c.new_path(); [c.line_to(*q) for q in P[4:27]]; rgb(c,CD); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for(fx,fy) in legs: limb(c,fx*.9,-40,fx,fy-14,24,CB,0,6); el(c,fx-6,fy-9,32,13); fs(c,CL,6)
    el(c,0,-95,64,78); fs(c,CB,7); el(c,0,-82,42,56); rgb(c,CL); c.fill()
    for h,sx in((hl,-1),(hr,1)): limb(c,sx*48,-128,h[0],h[1],20,CB,0,6); el(c,h[0],h[1],15,15); fs(c,CL,6)
    if hold: hold(c)
    for sx in(-1,1):
        c.new_path(); c.move_to(sx*28,-285); c.curve_to(sx*40,-350,sx*76,-362,sx*82,-345); c.curve_to(sx*92,-310,sx*86,-280,sx*74,-262); c.close_path(); fs(c,CB,7)
        el(c,sx*63,-306,11,22,sx*.35); rgb(c,'#ffb3a0'); c.fill()
    c.new_path(); c.move_to(-56,-168); c.curve_to(-20,-142,20,-142,56,-168); c.line_to(52,-146); c.line_to(0,-104); c.line_to(-52,-146); c.close_path(); fs(c,'#33b06a',6)
    el(c,0,-226,94,80); fs(c,CB,7)
    for k in(-1,0,1): c.move_to(k*17,-300+abs(k)*4); c.line_to(k*13,-272)
    rgb(c,CD); c.set_line_width(9); c.stroke()
    el(c,0,-192,56,38); rgb(c,CL); c.fill()
    for sx in(-1,1): el(c,sx*68,-200,17,12); rgb(c,'#ff8f8f',.8); c.fill()
    for sx in(-1,1): eye(c,sx*37,-240,29,36,(look[0]*face,look[1]),lid,CB,ek,pup,brow,sx)
    mouth(c,0,-178,26,mk,t,mo)
    if mk in('smile','grin','flat'):
        rr(c,-9,-174,18,17,4); fs(c,'#ffffff',4)
    el(c,0,-205,14,10); fs(c,'#5b2a2a',0)
    c.restore()

# ---------- helpers for scenes
def cam(c,cx,cy,z,sh=0,t=0): 
    c.translate(540+sh*math.sin(t*71),960+sh*math.cos(t*57)); c.scale(z,z); c.translate(-cx,-cy)
def rays(c,cx,cy,a,b,t,n=18):
    c.rectangle(-50,-50,1180,2020); rgb(c,a); c.fill()
    for i in range(n):
        q=i*2*math.pi/n+t*.25; c.move_to(cx,cy); c.line_to(cx+2400*math.cos(q),cy+2400*math.sin(q)); c.line_to(cx+2400*math.cos(q+math.pi/n),cy+2400*math.sin(q+math.pi/n)); c.close_path()
    rgb(c,b); c.fill()
def sparkles(c,x,y,r,t,n=6,sz=26):
    for i in range(n):
        a=i*2*math.pi/n+.4; k=max(0,math.sin(t*4+i*1.9)); star(c,x+r*math.cos(a),y+r*math.sin(a)*.8,sz*k,'#fffbe0',t)
def crumbs(c,x,y,t,seed,n=6):
    R=random.Random(seed)
    for i in range(n):
        u=(t*1.5+R.random())%1; el(c,x+R.uniform(-60,60)*(.4+u),y+u*u*150-u*50,7,7); rgb(c,'#ff9d1c',1-u*.6); c.fill()
def back_set(c,t,wind=0,shake=0,cloth=0,fa=None):
    room(c,t,wind,shake); fan(c,t*5 if fa is None else fa); cabinet(c); box(c,cloth,t)
GX,GY,GS=250,1560,.8
CX,CY=815,1580
SLOT=dict(pl=(540,1384),s1=(700,1690),s2=(420,1720),cu=(930,1665))

def scene1(c,t): # 0-5
    if t<3.35:
        z=kf(t,(0,2.5),(1.35,2.3),(2.0,1.08)); cx=540; cy=kf(t,(0,1270),(1.35,1270),(2.0,1130))
        c.save(); cam(c,cx,cy,z); back_set(c,t)
        g=back((t-1.55)/.45); ch=back((t-1.75)/.45)
        star_=t>2.75
        gx=lerp(-260,GX,g); cx_=lerp(1330,CX,ch)
        lk=(kf(t,(2.6,.9),(2.85,1)),kf(t,(2.6,.8),(2.85,.0)))
        hop=abs(math.sin(t*9))*30 if t<2.6 else 0
        golu(c,gx,GY-hop,GS,t,look=lk,ek='heart' if 1.9<t<2.6 else '',mk='grin' if t<2.65 else 'flat',ear=.5*math.sin(t*9) if t<2.6 else 0,brow=(0,-8) if t<2.65 else (.35,8))
        sl=(960,1690); 
        slipper(c,*SLOT['s1']); slipper(c,*SLOT['s2'],.2); table(c); plate(c,*SLOT['pl'])
        laddoo(c,540,1335); sparkles(c,540,1330,110,t,7,34)
        cushion(c,*SLOT['cu'],.1)
        chiku(c,cx_,CY-hop*1.2,1.05,t,look=(-lk[0],lk[1]),ek='heart' if 2.05<t<2.6 else '',mk='grin' if t<2.65 else 'flat',brow=(0,-6) if t<2.65 else(.4,6))
        c.restore()
        if t<1.6:
            k=back(t/.25+.35)*(1-ss((t-1.35)/.25)); text(c,'THE LAST',540,430,150,'#ffffff',rot=-.04,sc=k); text(c,'LADDOO!',540,590,190,'#ffd23f',rot=-.04,sc=k)
        if 2.65<t: k=back((t-2.65)/.2); text(c,'!',227,770,170,'#ffd23f',rot=-.12,sc=k); text(c,'!',835,960,150,'#ffd23f',rot=.12,sc=k)
    else:
        u=t-3.35; k=ss(u/.18); nar=kf(t,(3.6,.12),(4.5,.4))
        c.save(); c.translate(-1080*(1-k),0); c.new_path(); c.move_to(0,0); c.line_to(1080,0); c.line_to(1080,1010); c.line_to(0,910); c.close_path(); c.clip()
        rays(c,540,500,'#ffcf4a','#ffb52e',t); z=2.15+u*.06; golu(c,540,1590,z,t,look=(.15,.35),lid=nar,brow=(.42,16),mk='flat',pup=.42); c.restore()
        c.save(); c.translate(1080*(1-k),0); c.new_path(); c.move_to(0,910); c.line_to(1080,1010); c.line_to(1080,1920); c.line_to(0,1920); c.close_path(); c.clip()
        rays(c,540,1500,'#4fc6b4','#39b0a0',-t); chiku(c,540,2230,3.2+u*.09,t,look=(-.1,.35),lid=nar,brow=(.45,14),mk='flat',pup=.42,shadow=False); c.restore()
        c.move_to(0,910+0); c.line_to(1080,1010); rgb(c,'#ffffff',k); c.set_line_width(22); c.stroke()

def scene2(c,t): # 5-15
    rum=1 if 11.4<t<13.7 else 0; ra=bump(t,11.3,13.8) if rum else 0
    z=kf(t,(5,1.08),(7.2,1.08),(9.5,1.22),(11,1.22),(11.5,1.45),(13.6,1.55),(13.9,1.12)); cx=kf(t,(7.2,540),(9.5,490),(11,490),(11.5,400),(13.6,390),(13.9,540)); cy=kf(t,(7.2,1130),(9.5,1190),(11.5,1260),(13.6,1290),(13.9,1140))
    c.save(); cam(c,cx,cy,z,ra*13,t); random.seed(int(t*30)); back_set(c,t,shake=ra)
    # golu tiptoe
    n=5; st=cl((t-7.2)/3.2)*n; i=min(int(st),n-1); f=ss((st-i)/.65) if st<n else 1; gx=GX+ (i+f)*18 if t>7.2 else GX
    lift=math.sin(math.pi*cl((st-i)/.65))*60 if 0<st<n else 0
    legs=(lift,0) if i%2 else(0,lift)
    p=dict(look=(.9,.1),mk='smile'); trunk=None
    if t<6.2: p=dict(look=(.95,.2),mk='flat',lid=.35,brow=(.35,8))
    elif t<7.2: p=dict(look=(.95,.2),mk='grin',brow=(0,-14))
    elif t<10.4: p=dict(look=(.95,.25) if (t*1.2)%2<1.5 else (.0,0),mk='teeth',brow=(-.15,-12),rot=.05*math.sin(st*math.pi),sq=-.05*math.sin(math.pi*cl((st-i)/.65)))
    if 10.4<=t<11.4:
        u=ss((t-10.4)/.8); tip=tr(gx,GY,GS,lerp(330,495,u),lerp(1350,1275,u)); trunk=((40,-330),(lerp(40,150,u),lerp(-215,-420,u)),tip); p=dict(look=(.95,.7),mk='grin',brow=(-.1,-10))
    if rum:
        sh=12*math.sin(t*55); tip=tr(gx,GY,GS,lerp(470,440,ra),1290+8*math.sin(t*60)); trunk=((40,-330),(140,-400),tip)
        p=dict(look=(.1,.95),mk='wob',brow=(-.4,-16),tw=30*math.sin(t*38)*ra,tum=.25*abs(math.sin(t*19))*ra,ear=.4*math.sin(t*40)*ra,pup=.35)
    if t>=13.7: p=dict(look=(.95,.1),mk='teeth',brow=(-.35,-12),pup=.38)
    golu(c,gx,GY,GS,t,legs=legs if 0<st<n else(0,0),trunk=trunk,**p)
    if t>=13.9: sweat=(t-13.9); el(c,gx-150,1130+sweat*70,13,20); fs(c,'#7fd6ff',5)
    j=ra*abs(math.sin(t*45))*22
    slipper(c,SLOT['s1'][0],SLOT['s1'][1]-j); slipper(c,SLOT['s2'][0],SLOT['s2'][1]-j*.8,.2); table(c); plate(c,540,1384-j*.7); laddoo(c,540,1335-j*1.6); sparkles(c,540,1330,105,t,5,24); cushion(c,SLOT['cu'][0],SLOT['cu'][1]-j*.5,.1)
    # chiku
    if t<6.6:
        lid=kf(t,(5,.4),(5.4,.35),(5.9,.85),(6.05,.55),(6.6,1)); chiku(c,CX,CY,1.05,t,look=(-.9,.1),lid=lid,mk='open' if 5.3<t<5.95 else 'flat',mo=bump(t,5.3,5.95)*1.3+.05,rot=kf(t,(5.9,0),(6.6,.12)),brow=(.2,6))
    elif t<13.72:
        b=math.sin(t*2.6); chiku(c,CX,CY-j,1.05,t,ek='shut',mk='open',mo=.35+.2*b,rot=.12,sq=.03*b,brow=(0,2))
        for k in range(3):
            u=((t-6.6)*.55+k/3)%1
            if t-6.6>k*.6: text(c,'Z',CX-10-u*120,1230-u*230,50+60*u,'#ffffff',rot=.25*math.sin(u*9),sc=min(1,u*5)*(1-ss((u-.75)/.25)))
    else:
        u=(t-13.72); chiku(c,CX,CY-140*bump(u,0,.35),1.05,t,look=(-.95,.1),pup=.3,mk='open',mo=.8,sq=-.15*bump(u,0,.4),hl=(-95,-190),hr=(95,-190),brow=(-.1,-16),tail=30)
    c.restore()
    if rum and ra>.12: text(c,'GRRRUMBLE!',540+8*math.sin(t*50),480,150,'#ff6b4a',rot=-.06+.02*math.sin(t*44),sc=.9*min(1,ra*1.8)*(1+.06*math.sin(t*30)))
    if t>13.75: text(c,'!!',850,930,170,'#ffd23f',rot=.12,sc=back((t-13.75)/.2))

FLY=[('pl',18.7,19.6),('s2',19.0,20.2),('s1',19.5,20.9),('cu',20.2,21.6)]
def drawitem(c,k,x,y,r,s):
    {'pl':plate,'s1':slipper,'s2':slipper,'cu':cushion}[k](c,x,y,r,s)
def scene3(c,t): # 15-26.2
    wind=kf(t,(18.4,0),(18.9,1),(23.6,1),(24.0,0)); suck=18.4<t<23.9
    z=kf(t,(15,1.12),(16,1.08),(17.4,1.08),(18.2,1.12),(23.6,1.12),(24.2,1.26),(25.3,1.32),(26.0,1.4)); cx=kf(t,(15,540),(23.6,540),(24.2,505),(26,500)); cy=kf(t,(15,1140),(23.6,1140),(24.2,1190),(26,1170))
    c.save(); cam(c,cx,cy,z,wind*3,t); back_set(c,t,wind=wind*.9)
    gx=340; tipw=(590,1200)
    # chiku path
    has=t>15.55
    # suction bulge
    bul=None
    for k,a,b in FLY:
        if b<=t<b+.35: bul=1-(t-b)/.35
    p=dict(look=(.9,.2),mk='flat',brow=(-.2,-6))
    trunk=None; infl=0
    if t<15.6: p=dict(look=(.95,.1),mk='teeth',brow=(-.35,-12),pup=.38)
    elif t<17.3: p=dict(look=(.95,.1),mk='open',mo=.7,brow=(-.35,-12))
    elif t<18.0: p=dict(look=(.3,-.9),mk='grin',brow=(0,-18))
    if 18.0<=t<18.45: infl=ss((t-18)/.4)*.3
    if 18.0<=t<24.2:
        u=ss((t-18.0)/.4); j=6*math.sin(t*60)*wind; tip=tr(gx,GY,GS,lerp(420,tipw[0],u)+j,lerp(1350,tipw[1],u)); trunk=((40,-300),(170,-460+j),tip)
        infl=lerp(infl,.55,ss((t-18.4)/4)) if t>18.45 else infl
        p=dict(look=(.95,.05),mk='flat',brow=(.45,10),lid=.15,ear=-.5+.15*math.sin(t*40)*wind)
    if t>=24.0: # tickle
        u=t-24.0; wg=12*math.sin(t*28); tip=tr(gx,GY,GS,tipw[0]+wg*.5,tipw[1]); trunk=((40,-300),(170,-460),tip); infl=.55
        a1=bump(t,24.6,25.1); a2=kf(t,(25.2,0),(25.9,1))
        p=dict(look=(.9,.2),mk='wob',brow=(-.2,-10),ear=.2*math.sin(t*20))
        if t>24.6: p=dict(ek='',look=(.2,-.9),lid=.25+.4*max(a1,a2),mk='open',mo=.35+.75*max(a1,a2),brow=(-.35,-18),hrot=-.10*max(a1,a2),ear=.35*max(a1,a2))
        infl=.55+.25*max(a1,a2)
    # items behind golu's trunk
    golu(c,gx,GY,GS,t,trunk=trunk,bulge=bul,tum=infl,wt=1+.12*wind,**p)
    if 17.35<t<18.1:
        k=back((t-17.35)/.25); star(c,gx+10,985-10,95*k,'#fff3a0',t*2,10,.7); el(c,gx+10,975,34*k,38*k); fs(c,'#ffe14a',6); rr(c,gx-6,1010,32,20,5); fs(c,'#9aa7b5',5)
    table(c)
    if wind>0:
        R=random.Random(3)
        for i in range(26):
            a=R.uniform(-.75,.75); u=1-((t*R.uniform(1.5,2.3)+R.random())%1); r0=60+u*560; r1=r0+90*u+20
            c.new_path(); c.move_to(tipw[0]+20+r0*math.cos(a),tipw[1]+r0*math.sin(a)); c.line_to(tipw[0]+20+r1*math.cos(a),tipw[1]+r1*math.sin(a)); rgb(c,'#ffffff',.85*wind*(1-u*.4)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k,a,b in FLY:
        x,y=SLOT[k]
        if t<b:
            u=cl((t-a)/(b-a)); v=u*u; jj=6*math.sin(t*50) if wind>.3 and u==0 else 0
            drawitem(c,k,lerp(x,tipw[0]+20,v)+130*math.sin(math.pi*u),lerp(y,tipw[1],v)-60*math.sin(math.pi*u),(.2 if k=='s2' else .1 if k=='cu' else 0)+u*9+jj*.01,1-.75*max(0,(u-.6)/.4))
    # chiku
    L=lambda x,y,r=54:(lambda c:laddoo(c,x,y,r))
    if t<15.2: chiku(c,CX,CY,1.05,t,look=(-.95,.1),mk='grin',brow=(.35,6))
    elif t<15.9:
        u=(t-15.2)/.7; go=u<.5; v=u*2 if go else (u-.5)*2; x=lerp(CX,650,v) if go else lerp(650,870,v); y=CY-230*math.sin(math.pi*u)
        chiku(c,x,y,1.05,t,look=(-.9,.2) if go else(.9,0),face=1 if go else -1,mk='grin',rot=-.35 if go else .2,hl=(-30,-330) if not go else(-110,-150),hr=(40,-330) if not go else(-90,-120),legs=((-50,-10),(50,10)),hold=L(5,-368) if not go else None,shadow=False)
    if t<15.55: laddoo(c,540,1335)
    if 15.9<=t<18.5:
        jig=abs(math.sin(t*9)); chiku(c,870,CY-45*jig,1.05,t,look=(-.8,.1),mk='grin',ek='happy' if t<17.4 else '',rot=.12*math.sin(t*9),hl=(-35,-330),hr=(35,-330),hold=L(0,-368),legs=((-34,-25*max(0,math.sin(t*9))),(34,-25*max(0,-math.sin(t*9)))))
    elif 18.5<=t<23.4:
        u=cl((t-19.2)/3.0); x=lerp(870,790,u); a=t*24; fr=ss((t-22.2)/1.2)
        x=lerp(x,720,fr); y=lerp(CY,1300,fr); y-=0
        lg=((34*math.cos(a),-14+18*math.sin(a)),(-34*math.cos(a),-14-18*math.sin(a)))
        chiku(c,x,y,1.05,t,look=(-.9,0),pup=.32,mk='open' if fr>0 else 'teeth',mo=.8,brow=(-.4,-14),rot=lerp(.32,1.45,fr),legs=lg,hl=(-35,-318),hr=(35,-318),hold=L(0,-352),shadow=fr<.1,
          tstretch=((30,-50),(-60+20*math.sin(t*30),-20),(-150,-70+14*math.sin(t*26)),(-235,-120+20*math.sin(t*33))) if fr<.3 else ((30,-50),(110,10),(90,90),(0,115+12*math.sin(t*30))))
        if fr<.5:
            for k in range(3): q=(t*3+k/3)%1; el(c,x+60+q*60,CY-10-q*30,20*(1-q)+5,14*(1-q)+4); rgb(c,'#fff0d8',.8*(1-q)); c.fill()
    elif t>=23.4: # stuck with tail over trunk tip
        w=14*math.sin(t*26); chiku(c,742,1385+6*math.sin(t*7),1.05,t,look=(-.7,-.5),pup=.36,mk='wob' if t>24.4 else 'teeth',brow=(-.4,-12),rot=.15,shadow=False,legs=((-28,14),(28,14)),hl=(20,-330),hr=(60,-325),hold=L(42,-368),
            tstretch=((-10,-50),(-160,0),(-190,-110+w),(-105+w*.6,-150+w)))
    if 23.25<t<23.75:
        q=(t-23.25)/.5
        for i in range(9): a=i*.7; el(c,690+190*q*math.cos(a),1290+190*q*math.sin(a),85*(1-q)+1,75*(1-q)+1); rgb(c,'#fff6e4',.95); c.fill()
    c.restore()
    if 18.7<t<22.6: text(c,'SLUUURP!',560,470,155,'#7fe3ff',rot=.05+.02*math.sin(t*22),sc=back((t-18.7)/.3)*(1-ss((t-22.3)/.3))*(1+.04*math.sin(t*26)))
    if 24.6<t<25.15: text(c,'Aah...',330,430,130,'#ffffff',rot=-.08,sc=back((t-24.6)/.2))
    if t>25.2: text(c,'AAAH...',540,420,130+60*ss((t-25.2)/.8),'#ffd23f',rot=-.05+.02*math.sin(t*40),sc=back((t-25.2)/.2))

def halves(t): # world pos of two halves while in the air; hit at 28.0 y=250
    u=(t-28.0)
    lx=lerp(540,470,cl(u/1.0)); rx=lerp(540,700,cl(u/1.0)); return lx,rx
def scene4(c,t): # 26.2-33
    if t<27.0:
        u=t-26.0; k=max(0,1-u*1.1)
        c.save(); cam(c,540,1140,1.08+.1*k,40*k,t); back_set(c,t,wind=-.7*bump(t,26,27.2),shake=k)
        gx=340; a=ss(u/.12); tip=tr(gx,GY,GS,640,1200)
        golu(c,gx-30*k,GY,GS,t,ek='squeeze',mk='open',mo=1.35,trunk=((40,-300),(170,-460),tip),wt=1.25,tum=.55*(1-a),sq=.12*k,hrot=.12*k,ear=1.1*k,brow=(.3,4)); table(c)
        # blast cone
        R=random.Random(9)
        for i in range(30):
            an=R.uniform(-.5,.5); d=(R.random()+u*2.2)%1; el(c,650+d*640*math.cos(an),1200+d*640*math.sin(an),(18+55*d),(14+42*d)); rgb(c,'#ffffff',.8*(1-d)*cl(k*3)); c.fill()
        for i,(kk,x1,y1) in enumerate((('pl',1500,700),('s2',1250,300),('cu',980,1660),('s1',300,-200))):
            v=u/1.0; drawitem(c,kk,lerp(650,x1,v),lerp(1200,y1,v)-(250*math.sin(math.pi*min(1,v)) if kk=='cu' else 0),v*14,min(1,.3+v*2))
        v=u; chiku(c,lerp(742,900,cl(v)),1385+cl(v)*195-260*math.sin(math.pi*cl(v)),1.05,t,look=(0,0),ek='squeeze',mk='open',mo=1,rot=v*13,hl=(-100,-170),hr=(100,-170),legs=((-50,8),(50,8)),shadow=False)
        laddoo(c,lerp(780,560,ss(v)),lerp(1000,-100,v),54,rot=v*10)
        c.restore()
        if u<.12+.2: rgb(c,'#ffffff',.9*(1-u/.2) if u<.2 else 0); c.paint()
        text(c,'AACHOOO!',540,470,150,'#ffd23f',rot=-.08,sc=back(u/.18)*(1-ss((u-.8)/.2)))
        return
    if t<29.3: # up at the fan
        c.save(); y=kf(t,(27.0,760),(27.75,470),(28.4,470),(29.3,1000)); hit=t-27.8
        cam(c,540,y,1.45,14*max(0,1-hit*4) if hit>0 else 0,t)
        fa=t*5 if hit<0 else 27.8*5+min(hit,.6)*1.2+max(0,hit-.6)*5
        room(c,t); fan(c,fa); cabinet(c); box(c,0,t)
        if hit<0:
            v=(t-27)/.8; laddoo(c,540+20*math.sin(v*3),lerp(1200,285,1-(1-v)**2),54,rot=t*9)
            for k in range(4): c.move_to(500+k*28,lerp(1200,285,1-(1-v)**2)+80); c.line_to(500+k*28,lerp(1200,285,1-(1-v)**2)+80+190*(1-v)); 
            rgb(c,'#ffffff',.8); c.set_line_width(9); c.stroke()
        else:
            sl=cl(hit/.75); d=60*ss(sl)+ (hit>.75)*90*(hit-.75); yy=285-40*math.sin(math.pi*sl)+max(0,hit-.75)**2*1500
            if hit<.45: star(c,540,280,330*back(hit/.12)*(1-ss((hit-.2)/.25)),'#ffffff',.3,8,.45); star(c,540,280,230*back(hit/.12)*(1-ss((hit-.2)/.25)),'#ffd23f',.3,8,.45)
            laddoo(c,540-d,yy,54,-1,-.35*sl-max(0,hit-.75)*2); laddoo(c,540+d,yy,54,1,.35*sl+max(0,hit-.75)*2); crumbs(c,540,300,hit*.6,2,12)
        c.restore()
        if 0<hit<.95: text(c,'TING!',540,1230,210,'#ffffff',rot=.06,sc=back(hit/.15)*(1-ss((hit-.75)/.2)))
        return
    # 29.3-33: catch
    z=kf(t,(29.3,1.08),(30.6,1.08),(32.2,1.24)); cy=kf(t,(29.3,1100),(30.6,1150),(32.2,1240)); c.save(); cam(c,540,cy,z); back_set(c,t)
    land=30.35; v=cl((t-29.3)/(land-29.3)); fy=lambda y1:lerp(100,y1,v*v)
    got=t>=land; sqz=.12*bump(t,land,land+.3)
    duo(c,t,got,v,sqz,'air')
    c.restore()
    if got and t<31.2: text(c,'PLOP!',540,520,170,'#ffd23f',rot=-.05,sc=back((t-land)/.18)*(1-ss((t-30.95)/.2)))
def hg(): return (300,1300)
def duo(c,t,got,v,sqz,mode):
    gx=300; lk=(.2,-1) if not got else((.4,.7) if t<31.4 else(.95,.1)); mk='open' if not got else 'grin'
    ek='' if t<32.1 else 'happy'
    tipw=(485,1318); tip=tr(gx,GY,GS,*tipw); trunk=((20,-270),(120,-180),tip)
    golu(c,gx,GY,GS,t,sq=sqz,look=lk,ek=ek,mk=mk,mo=.8,trunk=trunk,brow=(0,-10),slip=True)
    slipper(c,*SLOT['s2'],.2) if False else None
    table(c); 
    laddoo(c,tipw[0]+16,tipw[1]-58 if got else lerp(100,tipw[1]-58,v*v),54,-1,-.2 if got else v*6)
    cushion(c,815,1600,0,1.3)
    chiku(c,815,1540,1.05,t,sq=sqz,look=((-.3,-1) if not got else((-.3,.9) if t<31.4 else(-.95,-.1))),ek=ek,mk=mk,mo=.8,hl=(-84,-120),hr=(-34,-112),brow=(0,-8),shadow=False)
    laddoo(c,755,1385 if got else lerp(100,1385,v*v),46,1,.2 if got else -v*6+.2)
    if t>32.1: 
        for i in range(4): u=(t-32.1)*.9-i*.12; (0<u<1) and heart(c,560+60*math.sin(i*2+u*5),1200-u*330-i*20,24+i*4)

def scene5(c,t): # 33-40
    cloth=ss((t-35.6)/.7) if t<36.3 else 1
    z=kf(t,(33,1.24),(35.2,1.24),(35.9,1.9),(37.2,2.2),(37.35,1.1),(39,1.14),(39.6,1.5)); cx=kf(t,(33,540),(35.2,540),(35.9,790),(37.2,800),(37.35,540),(39,540),(39.6,800)); cy=kf(t,(33,1240),(35.2,1240),(35.9,930),(37.2,890),(37.35,1140),(39,1140),(39.6,930))
    c.save(); cam(c,cx,cy,z); room(c,t); fan(c,t*5); cabinet(c); 
    if t>36.2:
        c.save(); c.translate(800,860)
        for i in range(12): a=i*math.pi/6+t*.5; c.move_to(0,0); c.line_to(330*math.cos(a),330*math.sin(a)); c.line_to(330*math.cos(a+.26),330*math.sin(a+.26)); c.close_path()
        rgb(c,'#fff3a0',.75*ss((t-36.2)/.3)); c.fill(); c.restore()
    box(c,cloth,t)
    if t>36.2: sparkles(c,800,850,150,t,8,30)
    gx=300; bite=cl((t-33.2)/1.7)
    if t<37.25:
        tipw=(lerp(485,330,ss((t-33)/.35)),lerp(1318,1330,ss((t-33)/.35))); tip=tr(gx,GY,GS,*tipw)
        ch=.03*math.sin(t*16)
        golu(c,gx,GY,GS,t,sq=ch,ek='happy',mk='chew',trunk=((20,-270),(120,-180),tip),brow=(0,-6),ear=.15*math.sin(t*8),slip=True)
        table(c)
        r=54*(1-bite); r>8 and laddoo(c,tipw[0]-28,tipw[1]-45,r,-1); t<35.2 and crumbs(c,275,1310,t,5)
        cushion(c,815,1600,0,1.3); 
        if t<35.4 : chiku(c,815,1540,1.05,t,sq=-ch,ek='happy',mk='chew',hl=(-30,-155),hr=(30,-155),shadow=False); r>8 and laddoo(c,815,1372,r*.9,1); crumbs(c,815,1375,t,8)
        else: chiku(c,815,1540,1.05,t,ek='happy',mk='smile',shadow=False)
        if t<35.2:
            for i in range(3): u=(t*.6+i/3)%1; heart(c,560+50*math.sin(i*2+u*5),1190-u*330,26*math.sin(math.pi*u)+1)
    else:
        u=t-37.25; look2=38.5<t<39.0
        jmp=max(0,t-39.0)
        gl=(1,-.75) if not look2 else(1,.15); cl_=(-.5,-1) if not look2 else(-1,-.1)
        fin=t>39.0
        hop=abs(math.sin(jmp*11))*70
        golu(c,gx,GY-hop-60*bump(u,0,.35),GS,t,look=gl,pup=.34 if not fin else .52,mk='open' if not (look2 or fin) else 'grin',mo=1.25,brow=(0,-22),ek='heart' if fin else '',ear=.7*bump(u,0,.5)+(.6*math.sin(jmp*22) if fin else 0),slip=True,trunk=((60,-300),(180,-330),(190+20*math.sin(t*20),-470)) if fin else None)
        table(c); cushion(c,815,1600,0,1.3)
        chiku(c,815,1540-hop*1.2-90*bump(u,0,.35),.98,t,look=cl_,pup=.34 if not fin else .55,mk='open' if not(look2 or fin) else 'grin',mo=1.2,brow=(0,-14),ek='heart' if fin else '',hl=(-95,-200),hr=(95,-200),shadow=False)
    c.restore()
    if 37.3<t<38.45: text(c,'WHAAAT?!',540,420,170,'#ffd23f',rot=-.05+.015*math.sin(t*35),sc=back((t-37.3)/.18)*(1-ss((t-38.25)/.2)))
    if t>39.0:
        q=ss((t-39.1)/.55); bx,by=540+(800-cx)*z,960+(862-cy)*z; r=lerp(1700,255,q)
        c.save(); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc(bx,by,r,0,2*math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        text(c,'GOLU & CHIKU',540,1290,122,'#ffd23f',rot=-.03,sc=back((t-39.45)/.25) if t>39.45 else 0)

BREAKS=[0,5,15,26.0,33,40.6]; SC=[scene1,scene2,scene3,scene4,scene5]
def frame(t,scale=1):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,int(W*scale),int(H*scale)); c=cairo.Context(s); c.scale(scale,scale)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    i=max(k for k in range(5) if t>=BREAKS[k]-1e-6); SC[i](c,t); return s
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3].split(',')]; col=int(sys.argv[4]); sc=float(sys.argv[5]); w,h=int(W*sc),int(H*sc); rows=-(-len(ts)//col)
        S=cairo.ImageSurface(cairo.FORMAT_RGB24,col*w,rows*h); c=cairo.Context(S)
        for i,t in enumerate(ts):
            f=frame(t,sc); c.set_source_surface(f,i%col*w,i//col*h); c.paint(); c.set_source_rgb(0,0,0); c.set_font_size(18); c.rectangle(i%col*w,i//col*h,54,22); c.fill(); c.set_source_rgb(1,1,1); c.move_to(i%col*w+4,i//col*h+17); c.show_text(str(t))
        S.write_to_png(sys.argv[2])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-g','60','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b): s=frame(n/FPS); s.flush(); p.stdin.write(s.get_data())
        p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o)
