import os,math,random
from PIL import Image,ImageDraw,ImageFont
W,H,N=1120,300,48
def rgb(h): return tuple(int(h.lstrip("#")[i:i+2],16) for i in (0,2,4))
def mix(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
cs=[rgb(os.getenv("ACCENT1","#FDA4AF")),rgb(os.getenv("ACCENT2","#BE185D")),rgb(os.getenv("ACCENT3","#FDBA74"))]
def col(t): return mix(cs[0],cs[1],t*2) if t<.5 else mix(cs[1],cs[2],(t-.5)*2)
def font(n,b=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",n)
title=os.getenv("PROJECT_TITLE","RECIPE / API PLATFORM"); eyebrow=os.getenv("PROJECT_EYEBROW","APPLICATION ENGINEERING"); sub=os.getenv("PROJECT_SUBTITLE","PYTHON • FLASK • REST")
random.seed(8); stars=[(random.randint(650,1100),random.randint(25,270),random.random()*6.28) for _ in range(65)]
frames=[]
for k in range(N):
 t=k/N; im=Image.new("RGB",(W,H)); px=im.load()
 for x in range(W):
  c=mix((14,7,16),(35,13,28),x/W); g=col((x/W+t*.3)%1); f=max(0,1-abs(x-(850+160*math.sin(t*6.28))/550))*0.15
  for y in range(H): px[x,y]=tuple(int(c[i]*(1-f)+g[i]*f) for i in range(3))
 d=ImageDraw.Draw(im,"RGBA")
 for x in range(0,W,28): d.line((x,0,x,H),fill=(180,130,160,20))
 for y in range(0,H,28): d.line((0,y,W,y),fill=(180,130,160,20))
 x=int((t*1.6%1)*W); d.rectangle((x,20,x+4,H-15),fill=(*col(t),90))
 d.line((int(t*W),14,int(t*W)+210,14),fill=(*col(t),255),width=4)
 cx,cy=900,148
 for r in (100,72,42): d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(*col((t+r/300)%1),150),width=2)
 d.arc((cx-104,cy-104,cx+104,cy+104),int(t*360),int(t*360+105),fill=(*col(t),255),width=6)
 d.arc((cx-78,cy-78,cx+78,cy+78),int(-t*500),int(-t*500+65),fill=(*col((t+.3)%1),255),width=4)
 for i,(sx,sy,ph) in enumerate(stars):
  xx=sx+int(12*math.sin(t*6.28+ph)); yy=sy+int(9*math.cos(t*8+ph)); a=int(70+180*(.5+.5*math.sin(t*12+ph))); rr=2+(i%3)
  d.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=(*col((t+i/65)%1),a))
 d.text((58,54),eyebrow.upper(),font=font(15,True),fill=(*col(t),255))
 d.text((56,101),title,font=font(39,True),fill=(255,247,250,255))
 d.text((59,163),sub,font=font(14,True),fill=(245,205,220,255))
 d.rounded_rectangle((58,218,360,258),radius=6,fill=(35,15,29,240),outline=(*col(t),255),width=2)
 d.text((75,231),"LIVE SYSTEM  /  PORTFOLIO",font=font(12,True),fill=(255,240,245,255))
 d.ellipse((58,278,68,288),fill=(*col(t),int(80+175*(.5+.5*math.sin(t*12)))))
 frames.append(im.convert("P",palette=Image.Palette.ADAPTIVE,colors=160))
frames[0].save("assets/project-cover.gif",save_all=True,append_images=frames[1:],duration=85,loop=0,optimize=True)
fw,fh=1120,100; foot=[]
for k in range(24):
 t=k/24; im=Image.new("RGB",(fw,fh),(18,8,17)); d=ImageDraw.Draw(im,"RGBA")
 for x in range(fw): d.line((x,50,x,51),fill=(*col((x/fw+t*.7)%1),140))
 for i in range(25):
  x=int((i*53+t*fw*1.5)%fw); d.ellipse((x-4,45,x+4,55),fill=(*col((t+i/25)%1),255))
 d.text((fw//2,18),"SYSTEMS  /  AUTOMATION  /  ENGINEERING",font=font(13,True),fill=(255,240,245),anchor="mt")
 d.text((fw//2,70),"RAHUL BONKUR  •  BUILT TO RUN",font=font(10,True),fill=(*col(t),255),anchor="mt")
 foot.append(im.convert("P",palette=Image.Palette.ADAPTIVE,colors=128))
foot[0].save("assets/project-footer.gif",save_all=True,append_images=foot[1:],duration=95,loop=0,optimize=True)
