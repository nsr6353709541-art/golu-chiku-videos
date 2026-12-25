from ep2 import *
import ep1
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s,c
s,c=surf(800,800); c.save(); c.translate(0,-120); rays(c,400,550,'#ffcf4a','#ffb52e',0.1); c.restore()
c.save(); golu(c,335,850,1.05,0,look=(.55,.15),mk='grin',brow=(0,-10),ear=.1,trunk=((10,-300),(-20,-225),(-80,-250))); chiku(c,585,865,1.22,0,look=(-.3,-.35),mk='grin',brow=(0,-6),hl=(-60,-120)); c.restore(); s.write_to_png('Laddoo_Gang_Toons_Logo.png')
s,c=surf(2560,1440)
c.save(); c.translate(1280-540*1.0,-660); park(c,0,wide=1200,bushx=None)
R=random.Random(12)
for x in(-560,-250,1330,1640): bush(c,x,1285,.9+.2*R.random())
for x,y,k in((-520,1010,1),(-820,820,1.1),(1500,900,1),(1720,760,1.2),(520,790,.8)): cloud(c,x,y,k)
for x in range(-700,1900,170): flower(c,x+R.uniform(-40,40),R.uniform(1790,2030),R.choice(['#ff7aa8','#ffffff','#b58bff']),0)
c.restore()
golu(c,680,935,.62,0,look=(.6,.1),mk='grin',brow=(0,-10),ear=.2); 
balloon(c,1985-20,470,(1880-60*1.12,935-190*1.12),.95,.08); chiku(c,1880,935,1.12,0,look=(-.6,-.3),mk='grin',hl=(-62,-190),hr=(62,-90))
text(c,'LADDOO GANG',1282,655,120,'#ffd23f',rot=-.02,lw=.2); text(c,'TOONS',1275,795,132,'#ffffff',rot=-.02)
text(c,'Funny cartoons for kids!',1275,898,46,'#ffffff',lw=.24)
s.write_to_png('Laddoo_Gang_Toons_Banner.png')
# safe-area preview
s2,c2=surf(1546,423); c2.set_source_surface(s,-507,-508); c2.paint(); s2.write_to_png('safe.png')
