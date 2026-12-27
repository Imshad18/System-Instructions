import numpy as np, os
from PIL import Image
O='/home/claude/system-instructions/world/tex/'; os.makedirs(O,exist_ok=True)
def fbm(n,seed,beta=2.0,lo=1,hi=1e9,ax=1.0,ay=1.0):
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.standard_normal((n,n))); fy=np.fft.fftfreq(n)[:,None]*n*ay; fx=np.fft.rfftfreq(n)[None]*n*ax; k=np.hypot(fx,fy); k[0,0]=1; a=k**(-beta/2)*(k>=lo)*(k<=hi); a[0,0]=0; g=np.fft.irfft2(f*a,(n,n)); return g/g.std()
def warp(im,dx,dy):
    n=im.shape[0]; y,x=np.mgrid[0:n,0:n].astype(np.float32); X=(x+dx)%n; Y=(y+dy)%n; x0=X.astype(int)%n; y0=Y.astype(int)%n; fx=X-np.floor(X); fy=Y-np.floor(Y); x1=(x0+1)%n; y1=(y0+1)%n; return (im[y0,x0]*(1-fx)+im[y0,x1]*fx)*(1-fy)+(im[y1,x0]*(1-fx)+im[y1,x1]*fx)*fy
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def save(n,c,h=None,ns=1.0,rough=None,metal=0,q=88):
    Image.fromarray((np.clip(c,0,1)*255+.5).astype(np.uint8)).save(O+n+'_c.webp',quality=q,method=5)
    if h is not None:
        dx=(np.roll(h,-1,1)-np.roll(h,1,1))*ns; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*ns; z=np.ones_like(h); l=np.sqrt(dx*dx+dy*dy+1); N=np.stack([-dx/l,dy/l,z/l],-1)*.5+.5; Image.fromarray((N*255+.5).astype(np.uint8)).save(O+n+'_n.webp',quality=80,method=5)
    if rough is not None:
        r=np.clip(rough,0,1); Image.fromarray((np.stack([np.ones_like(r),r,np.full_like(r,metal)],-1)*255+.5).astype(np.uint8)).save(O+n+'_r.webp',quality=82,method=5)
    print(n,(np.clip(c,0,1)**2.2).reshape(-1,3).mean(0).round(3).tolist())
def veins(n,seed,w,sc=1.6,am=90,fine=0,A=(2,-1)):
    # long lines that wander: a tilted ramp, bent by large slow noise and shaken by small noise
    y,x=np.mgrid[0:n,0:n].astype(np.float32)/n; k=max(1,int(round(sc)))
    p=(A[0]*x+A[1]*y)*k+fbm(n,seed,3.6,1,9)*.34*am/90+fbm(n,seed+1,2.7,6,90)*.045*am/90+fbm(n,seed+2,1.9,40,600)*.006
    g=np.abs((p%1)-.5)*2; m=fbm(n,seed+3,2.8,1,14); W=w*np.exp(m*.75)
    core=np.clip(1-g/W,0,1)**.8; halo=np.clip(1-g/(W*5),0,1)**2*.30
    return np.clip(core+halo,0,1)*ss(-1.1,.7,fbm(n,seed+4,3.0,1,10))
def lerp(a,b,t): return a+(np.asarray(b,dtype=np.float32)-a)*t[...,None]
def slabs(img,k,joint=2,jc=(.32,.29,.25),seed=3):
    # k x k tiles, each a different cut of the stone, with a thin joint
    n=img.shape[0]; t=n//k; o=np.zeros_like(img); r=np.random.default_rng(seed); m=np.zeros((n,n),np.float32)
    for i in range(k):
        for j in range(k):
            a,b=r.integers(0,n,2); s=np.roll(np.roll(img,a,0),b,1)[:t,:t]; s=[s,s[::-1],s[:,::-1],s[::-1,::-1]][r.integers(4)]; o[i*t:(i+1)*t,j*t:(j+1)*t]=s*(1+r.normal()*.025)
    y,x=np.mgrid[0:n,0:n]; d=np.minimum(np.minimum(x%t,t-1-x%t),np.minimum(y%t,t-1-y%t)); m=(1-ss(joint*.4,joint*1.2,d.astype(np.float32))); return lerp(o,jc,m),m
n=2048
# warm white marble
b=fbm(n,1,2.8,1,200); c=np.ones((n,n,3),np.float32)*np.array([.86,.83,.775],np.float32); c+=(b*.016)[...,None]
c=lerp(c,(.70,.66,.60),ss(.1,2.2,warp(fbm(n,2,3.2,1,20),fbm(n,5,3.2,1,12)*90,b*70))*.42)
c=lerp(c,(.40,.36,.315),veins(n,11,.050,1,110,A=(2,-1))*.82); c=lerp(c,(.55,.45,.31),veins(n,31,.022,1,120,A=(1,-2))*.6); c=lerp(c,(.50,.47,.42),veins(n,51,.026,2,90,A=(2,-1))*.5); c=lerp(c,(.56,.53,.48),veins(n,57,.018,3,70,A=(1,1))*.35)
c+=(fbm(n,8,.6,60)*.005)[...,None]
f,m=slabs(c,2,2.2); save('s.marble',f,-m*1.0,1.2,.12+.05*ss(-1,2,fbm(n,9,2.2,2,80))+m*.5)
# dark stone with pale veins
b=fbm(n,61,2.6,1,300); c=np.ones((n,n,3),np.float32)*np.array([.15,.128,.112],np.float32); c+=(b*.013)[...,None]; c=lerp(c,(.26,.215,.18),ss(.2,2.4,fbm(n,62,3.0,1,40))*.6)
c=lerp(c,(.74,.67,.57),veins(n,71,.022,1,120,A=(1,-2))*.9); c=lerp(c,(.55,.39,.22),veins(n,81,.014,1,130,A=(2,-1))*.75); c=lerp(c,(.50,.45,.39),veins(n,91,.012,2,90,A=(1,-1))*.6); c=lerp(c,(.42,.37,.32),veins(n,95,.010,3,80,A=(1,2))*.4)
f,m=slabs(c,1,2,(.03,.025,.02)); save('s.nero',f,-m,1.0,.13+.05*ss(-1,2,fbm(n,69,2.2,2,80))+m*.4)
# travertine: bands and small holes
b=fbm(n,101,2.4,1,400,1,.16); c=np.ones((n,n,3),np.float32)*np.array([.70,.60,.47],np.float32); c+=(b*.035)[...,None]*np.array([1,.95,.85],np.float32); c=lerp(c,(.52,.41,.29),ss(.5,2,fbm(n,102,2.6,1,90,1,.12))*.55); h=fbm(n,103,1.4,20,260,1,.35)+fbm(n,104,2.4,1,30,1,.12)*.8; ho=ss(2.2,2.8,h); c=lerp(c,(.30,.22,.15),ho*.8); f,m=slabs(c,2,2.5,(.35,.28,.2),7); save('s.trav',f,-ho*2-m*1.5,.9,.42+.1*ho+m*.3)
# asphalt, wet
n=1024
b=fbm(n,111,1.2,30,900); g=fbm(n,112,.5,200); c=np.ones((n,n,3),np.float32)*.13+(b*.016+g*.022)[...,None]; cr=veins(n,121,.006,1,120)*.9; c=lerp(c,(.05,.05,.05),cr); pud=ss(.1,1.1,fbm(n,115,3.0,1,40)); save('s.asphalt',c,b*.5+g*.35-cr*2,.55*(1),np.clip(.62-.56*pud,.04,1))
# board-marked concrete
n=1024
b=fbm(n,131,2.2,1,300); y=np.mgrid[0:n,0:n][0]; bd=(y//128); r=np.random.default_rng(5).normal(size=8); c=np.ones((n,n,3),np.float32)*np.array([.43,.415,.39],np.float32); c+=(b*.02+r[bd]*.022+fbm(n,132,1.6,6,400,.08,1)*.016)[...,None]; e=np.minimum(y%128,127-y%128).astype(np.float32); j=1-ss(.5,3,e); pit=ss(2.6,3.1,fbm(n,133,1.0,40,300)); c=lerp(c,(.2,.19,.18),np.maximum(j*.5,pit*.7)); save('s.board',c,fbm(n,132,1.6,6,400,.08,1)*.4-j*2-pit*2+r[bd]*.6,.9,.78+.08*b/3)
# brushed metal: roughness and fine lines only
b=fbm(n,141,1.0,2,512,.02,1); s=ss(1.6,3.4,fbm(n,142,1.4,3,300,.3,1)); c=np.ones((n,n,3),np.float32)*(.92+b[...,None]*.02-s[...,None]*.05); save('s.brush',c,b*.35,.25,.34+b*.05+s*.12+.05*fbm(n,143,2.6,1,30),1)
# old plaster with stains, and painted metal with wear
b=fbm(n,151,2.4,1,300); c=np.ones((n,n,3),np.float32)*np.array([.72,.69,.63],np.float32)+(b*.012)[...,None]; c=lerp(c,(.52,.47,.40),ss(.6,2.4,fbm(n,152,2.8,1,30))*.12); save('s.wallold',c,b*.8,.5,.82+b*.03)
b=fbm(n,161,2.0,2,300); sc=ss(1.9,2.4,fbm(n,162,1.5,8,300,1,.35)); c=np.ones((n,n,3),np.float32)*(.86+b*.02)[...,None]; c=lerp(c,(.30,.24,.19),sc*.8); save('s.paint',c,b*.25-sc*1.2,.5,.46+.05*b/2+sc*.3)

# polished grey concrete floor with joints and wear
n=2048; b=fbm(n,171,2.4,1,400); c=np.ones((n,n,3),np.float32)*np.array([.50,.485,.46],np.float32); c+=(b*.022)[...,None]; c=lerp(c,(.36,.345,.325),ss(.3,2.2,fbm(n,172,2.9,1,40))*.5); c=lerp(c,(.60,.585,.56),ss(.8,2.4,fbm(n,173,2.4,2,120))*.35); sc=ss(2.0,2.8,fbm(n,174,1.3,20,500,.25,1)); c=lerp(c,(.42,.40,.38),sc*.35); y,x=np.mgrid[0:n,0:n]; j=np.minimum(np.minimum(x,n-1-x),np.minimum(y,n-1-y)).astype(np.float32); m=1-ss(1.5,4,j); c=lerp(c,(.16,.15,.14),m); save('s.screed',c,b*.2-m*2,.5,.30+.10*ss(-1,2,fbm(n,175,2.6,1,60))+sc*.15+m*.4)
