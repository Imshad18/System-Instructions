import numpy as np, glob, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O='/home/claude/system-instructions/world/tex/'; Image.MAX_IMAGE_PIXELS=None
def ortho(path,N,lon0,lat0,sun,out,bg=(12,11,10),gamma=1.0):
    im=np.asarray(Image.open(path).convert('RGB')).astype(np.float32)/255; h,w=im.shape[:2]; y,x=np.mgrid[0:N,0:N].astype(np.float32); u=(x-N/2)/(N*.40); v=-(y-N/2)/(N*.40); r2=u*u+v*v; z=np.sqrt(np.clip(1-r2,0,1)); c,s=math.cos(lat0),math.sin(lat0); Y=v*c+z*s; Z=z*c-v*s; lat=np.arcsin(np.clip(Y,-1,1)); lon=np.arctan2(u,Z)+lon0; px=((lon/(2*np.pi)+.5)%1*(w-1)).astype(int); py=((.5-lat/np.pi)*(h-1)).astype(int); col=im[py,px]**gamma; L=np.array(sun,dtype=np.float32); L/=np.linalg.norm(L); d=np.clip(u*L[0]+v*L[1]+z*L[2],0,1)**.75; a=np.clip((1-np.sqrt(r2))*N*.4,0,1)[...,None]; bgc=np.array(bg,dtype=np.float32)/255; o=col*d[...,None]*1.15*a+bgc*(1-a); Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(O+out,quality=88)
E1=sys.argv[1]; M1=sys.argv[2]
ortho(E1,1024,1.35,.35,(-.5,.35,.8),'s.p1_c.webp',(14,13,12)); ortho(M1,1024,0,0,(.75,.2,.62),'s.p2_c.webp',(14,13,12))
S=2; W,H=1400*S,1000*S; f=lambda k:ImageFont.truetype(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')[0],k*S)
im=Image.new('RGB',(W,H),(232,221,198)); d=ImageDraw.Draw(im); ink=(58,38,28); red=(176,58,36); cx,cy=W*.40,H*.52
for i in range(1,8): R=i*62*S; d.ellipse([cx-R,cy-R*.98,cx+R,cy+R*.98],outline=ink,width=S)
for i in range(72): a=i*math.pi/36; r1=434*S; r2=(446 if i%6 else 458)*S; d.line([cx+r1*math.cos(a),cy+r1*math.sin(a),cx+r2*math.cos(a),cy+r2*math.sin(a)],fill=ink,width=S)
pts=[]; 
for i in range(900): t=i/900*9*2*math.pi; r=(66+ (i/900)**1.6*340)*S; pts.append((cx+r*math.cos(t),cy+r*math.sin(t)))
d.line(pts,fill=red,width=3*S); d.ellipse([cx-58*S,cy-58*S,cx+58*S,cy+58*S],fill=ink); d.ellipse([pts[-1][0]-9*S,pts[-1][1]-9*S,pts[-1][0]+9*S,pts[-1][1]+9*S],fill=red)
x0=W*.77
for k in range(9): d.line([x0,(180+k*70)*S,x0+230*S,(180+k*70)*S],fill=ink,width=S); d.arc([x0,(180+k*70-26)*S,x0+52*S,(180+k*70+26)*S],0,40*k%360+10,fill=red,width=3*S)
d.text((60*S,46*S),'TRANSFER ORBIT',font=f(34),fill=ink); d.text((60*S,92*S),'nine burns, one plane',font=f(18),fill=ink); im.resize((1024,731),Image.LANCZOS).save(O+'s.p3_c.webp',quality=90)
W,H=1000*S,1300*S; im=Image.new('RGB',(W,H),(13,11,10)); d=ImageDraw.Draw(im); r=np.random.default_rng(4); px,py=W*.5,H*.36
for i in range(420): R=(20+r.random()**.7*1000)*S; a=r.random()*360; L=38+r.random()*6; c=[(236,214,176),(214,150,96),(245,238,224),(190,96,58)][r.integers(4)]; b=.25+r.random()*.75; d.arc([px-R,py-R,px+R,py+R],a,a+L,fill=tuple(int(v*b) for v in c),width=int(1+r.random()*2.5*S))
y=np.arange(W); hill=H*.84+np.cumsum(r.standard_normal(W))*.35*S+np.sin(y/W*5)*30*S; d.polygon([(0,H)]+[(int(a),int(b)) for a,b in zip(y[::4],hill[::4])]+[(W,H)],fill=(5,4,4)); im.resize((788,1024),Image.LANCZOS).save(O+'s.p4_c.webp',quality=90)
W,H=1400*S,900*S; im=Image.new('RGB',(W,H),(34,26,21)); d=ImageDraw.Draw(im); r=np.random.default_rng(12); x=0
while x<W:
    w=int((14+r.random()**2*150)*S); y=int(H*(.1+.75*r.random())); c=[(196,140,62),(120,76,38),(226,204,164),(74,48,32),(160,60,34),(24,19,16)][r.integers(6)]; d.rectangle([x,y,x+w,H],fill=c); d.rectangle([x,0,x+w,int(y*.35*r.random())],fill=c); x+=w+int(r.random()*10*S)
im=im.filter(ImageFilter.GaussianBlur(1)); im.resize((1024,658),Image.LANCZOS).save(O+'s.p5_c.webp',quality=90)
