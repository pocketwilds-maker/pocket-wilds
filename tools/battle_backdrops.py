import numpy as np, sys
from PIL import Image, ImageDraw
W,H=456,200; HZ=86
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
BAY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]
def c(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def mix(a,b,t): return a+(b-a)*t
class P:
    def __init__(s,seed): s.r=np.random.default_rng(seed); s.a=np.zeros((H,W,3)); s.X,s.Y=np.meshgrid(np.arange(W),np.arange(H))
    def grad(s,cols,y0,y1,n=10,mask=None):
        cols=[c(x) for x in cols]; t=np.clip((s.Y-y0)/max(1,y1-y0),0,.9999); q=np.floor(t*n+BAY*.95)/n; q=np.clip(q,0,1)*(len(cols)-1); i=np.minimum(q.astype(int),len(cols)-2); f=(q-i)[...,None]; C=np.array(cols); im=C[i]*(1-f)+C[i+1]*f
        m=(s.Y>=y0)&(s.Y<y1) if mask is None else mask; s.a[m]=im[m]
    def noise1(s,scale,octs=4):
        out=np.zeros(W); amp=1; tot=0
        for _ in range(octs):
            n=int(W/scale)+3; v=s.r.random(n); x=np.arange(W)/scale; i=x.astype(int); f=x-i; f=f*f*(3-2*f); out+=amp*(v[i]*(1-f)+v[i+1]*f); tot+=amp; amp*=.5; scale=max(2,scale/2)
        return out/tot
    def noise2(s,scale):
        n,m=int(H/scale)+3,int(W/scale)+3; v=s.r.random((n,m)); y,x=s.Y/scale,s.X/scale; i,j=y.astype(int),x.astype(int); fy,fx=y-i,x-j; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx)
        return (v[i,j]*(1-fx)+v[i,j+1]*fx)*(1-fy)+(v[i+1,j]*(1-fx)+v[i+1,j+1]*fx)*fy
    def range_(s,base,amp,scale,lit,dark,snow=None,snowd=14,bottom=HZ+6,octs=4,flat=0):
        n=s.noise1(scale,octs)
        if flat: n=np.where(n>flat,flat+(n-flat)*.12,n)
        y=(base-amp*n).astype(int); L,D=c(lit),c(dark); g=s.noise2(9)*.6+s.noise2(4)*.4
        sl=np.gradient(np.convolve(np.pad(y.astype(float),4,'edge'),np.ones(9)/9,'valid'))
        for x in range(W):
            top=max(0,y[x]); ys=np.arange(top,bottom); d=ys-top
            xs=np.clip((x+(g[ys,x]-.5)*46+d*.35).astype(int),0,W-1); sh=(g[ys,x]*.7+.15+np.clip(sl[xs]*.7,-.3,.3)+d*.003)>.52
            col=np.where(sh[:,None],D,L)
            if snow is not None:
                k=(ys<base-amp*.40+(g[ys,x]-.5)*22)&(d<snowd*(.6+g[ys,x]*1.2)); col=np.where(k[:,None],np.where(sh[:,None],mix(c(snow),D,.38),c(snow)),col)
            col[:1]=mix(col[:1],c('#ffffff'),.18); s.a[ys,x]=col
        return y
    def blob(s,cx,cy,rx,ry,col,al=1):
        m=((s.X-cx)/rx)**2+((s.Y-cy)/ry)**2<=1; s.a[m]=s.a[m]*(1-al)+c(col)*al if isinstance(col,str) else s.a[m]*(1-al)+col*al; return m
    def glow(s,cx,cy,rx,ry,col,al=.6):
        d=np.sqrt(((s.X-cx)/rx)**2+((s.Y-cy)/ry)**2); k=np.clip(1-d,0,1)**1.4
        lv=np.floor(k*6+BAY*.95)/6*al  # stepped and dithered, so the light fades out in pixels
        s.a=s.a*(1-lv[...,None])+c(col)*lv[...,None]
    def cloud(s,x,y,w,hi,lo):
        n=max(4,w//9)
        for col,dy in((lo,2),(hi,0)):
            for k in range(n):
                t=k/(n-1); r=(4+7*np.sin(np.pi*t))*w/60; m=((s.X-(x+t*w))**2+((s.Y-(y-r*.5+dy))*1.25)**2<=r*r)&(s.Y<=y+dy); s.a[m]=c(col)
    def round_trees(s,y0,pal,n,size,x0=0,x1=W,trunk='#5b4030'):
        for x in np.sort(s.r.uniform(x0,x1,n)):
            r=size*s.r.uniform(.75,1.25); y=y0+s.r.integers(-2,3); s.rect(x-1,y-r*.4,2,r*.9,trunk)
            for col,ox,oy,k in((pal[0],0,0,1),(pal[1],-.18,-.2,.78),(pal[2],-.3,-.4,.42)):
                for _ in range(3): 
                    a=s.r.uniform(-.25,.25,2); s.blob(x+(ox+a[0])*r,y-r*1.1+(oy+a[1])*r,r*k*.85,r*k*.75,col)
    def pines(s,y0,pal,n,h,x0=0,x1=W,snow=None):
        for x in np.sort(s.r.uniform(x0,x1,n)):
            hh=h*s.r.uniform(.7,1.25); y=y0+s.r.integers(-1,4); s.rect(x-1,y-3,2,4,'#4a3426')
            for t in range(int(hh)):
                yy=int(y-3-t); w=(hh-t)*.3*(.62+.38*((t%6)/6<.5))+.5
                if 0<=yy<H:
                    a,b=int(max(0,x-w)),int(min(W,x+w+1)); s.a[yy,a:b]=c(pal[0]); m=int((a+b)/2); s.a[yy,a:m]=c(pal[1])
                    if snow and (t%6)<2: s.a[yy,a:int(a+(b-a)*.7)]=c(snow)
    def rect(s,x,y,w,h,col,al=1):
        x0,x1,y0,y1=int(max(0,x)),int(min(W,x+w)),int(max(0,y)),int(min(H,y+h)); 
        if x1>x0 and y1>y0: s.a[y0:y1,x0:x1]=s.a[y0:y1,x0:x1]*(1-al)+(c(col) if isinstance(col,str) else col)*al
    def line(s,x0,y0,x1,y1,col,w=1,al=1):
        n=int(max(abs(x1-x0),abs(y1-y0),1))
        for k in range(n+1): s.rect(round(x0+(x1-x0)*k/n)-(w-1)//2,round(y0+(y1-y0)*k/n)-(w-1)//2,w,w,col,al)
    def dead(s,x,y,h,col,ang=-1.57,w=3,depth=5):
        if depth==0 or h<3: return
        x2,y2=x+np.cos(ang)*h,y+np.sin(ang)*h; s.line(x,y,x2,y2,col,w)
        for k in range(2 if depth<5 else 3): s.dead(x2 if k else x+(x2-x)*.7,y2 if k else y+(y2-y)*.7,h*s.r.uniform(.5,.72),col,ang+s.r.uniform(-.85,.85),max(1,w-1),depth-1)
    def ground(s,cols,y0=HZ,patch=None,pa=.5):
        s.grad(cols,y0,H,9)
        if patch:
            # patches squash toward the horizon, so the field looks like it lies flat
            d=np.maximum(s.Y-y0+4,.5)/(H-y0); u=(s.X-W/2)/(.25+d)/16+40; v=np.log(d+.05)*9+60
            g=np.sin(u*1.3+np.sin(v*1.7)*1.4)+np.sin(v*2.1+np.sin(u*.9)*1.8); m=(s.Y>=y0)&(g+BAY*.5>pa)
            s.a[m]=mix(s.a[m],c(patch),.55)
    def tufts(s,n,cols,y0=HZ+4,kind='v'):
        ys=y0+(H-y0)*s.r.random(n)**.8
        for y in np.sort(ys):
            x=s.r.uniform(0,W); k=1+(y-y0)/(H-y0)*3.2; col=cols[s.r.integers(len(cols))]
            if kind=='v':
                for o in(-1,0,1): s.line(x+o*k*.8,y,x+o*k*1.5,y-k*(1.7 if o==0 else 1.2),col)
            elif kind=='dot': s.rect(x,y,max(1,k*.8),max(1,k*.6),col)
            elif kind=='stone': s.blob(x,y,k*1.5+.6,k*.8+.5,cols[0]); s.blob(x-.4*k,y-.35*k,k*.9+.3,k*.4+.3,cols[1])
            elif kind=='flower': s.line(x,y,x,y-k*1.4,'#3f7d2e'); s.rect(x-k*.4,y-k*2,max(1,k*.9),max(1,k*.8),col)
    def disc(s,cx,cy,rx,ry,top,hi,rim,edge=None):
        s.blob(cx+2,cy+ry*.42,rx*1.04,ry,np.zeros(3),.28); s.blob(cx,cy+max(3,ry*.3),rx,ry,rim); s.blob(cx,cy,rx,ry,top)
        m=(((s.X-cx+rx*.08)/(rx*.86))**2+((s.Y-cy+ry*.12)/(ry*.8))**2<=1); g=s.noise2(5)+BAY*.35; k=m&(g>.62); s.a[k]=c(hi)
        s.blob(cx,cy+ry*.05,rx*.42,ry*.36,np.zeros(3),.07)
        if edge:
            for t in np.linspace(0,2*np.pi,int(rx*1.5)):
                x,y=cx+np.cos(t)*rx,cy+np.sin(t)*ry; h=s.r.uniform(1.5,3.2)*(1.6 if ry>16 else 1); s.line(x,y+1,x+s.r.uniform(-1.4,1.4),y-h,edge[s.r.integers(len(edge))])
    def plats(s,top,hi,rim,edge=None): s.disc(333,105,76,12.5,top,hi,rim,edge); s.disc(114,198,112,20,top,hi,rim,edge)
    def save(s,name):
        d=np.abs(s.X-W/2)/(W/2); v=np.clip(d-.72,0,1)*.45; s.a*=(1-v)[...,None]
        Image.fromarray(np.clip(s.a,0,255).astype('uint8')).resize((W*2,H*2),0).save(f'{name}.png')
def meadow():
    p=P(3); p.grad(['#4f9be8','#8cc8f6','#d9f0fb'],0,HZ+4); [p.cloud(*q,'#ffffff','#cfe4f5') for q in((20,30,70),(150,20,46),(262,38,92),(400,24,60))]
    p.range_(74,34,90,'#8fb9d6','#7aa6c8',snow='#eef7fd'); p.range_(84,26,70,'#7dbb66','#66a656'); p.round_trees(88,('#2f7a3a','#459a46','#79c25a'),46,8)
    p.ground(['#a5dc6a','#7cc250','#5aa53f'],patch='#6bb547'); p.tufts(170,['#4c9237','#8fd45c','#3f8232']); p.tufts(26,['#ffffff','#ffd95a','#f58fb4'],kind='flower'); p.plats('#8fd45f','#b4ea7c','#4f9139',['#5fae40','#a5e070']); p.save('meadow')
def lake():
    p=P(8); p.grad(['#3f8fe0','#83c6f2','#e8f6fb'],0,72); [p.cloud(*q,'#ffffff','#cde6f5') for q in((60,26,84),(230,18,50),(330,34,100))]
    y=p.range_(70,40,80,'#86a9c4','#6d90b0',snow='#f2f9fe',bottom=72); p.range_(74,14,60,'#5f9e6a','#4c8a5c',bottom=74); p.pines(75,('#2c6a4c','#3f8a5a'),44,12)
    p.grad(['#5fb4ea','#3a86d0','#4fa3de'],74,118,8)
    for _ in range(150):
        yy=p.r.integers(76,107); k=(yy-74)/34; p.rect(p.r.uniform(0,W),yy,2+k*p.r.uniform(3,12),1,['#bfe6fb','#8fd0f5','#2f74bd'][p.r.integers(3)])
    sh=(104+5*np.sin(np.arange(W)/31)+3*np.sin(np.arange(W)/11)).astype(int)
    for x in range(W): p.a[sh[x]:sh[x]+3,x]=c('#e9f8fb')
    m=p.Y>=(sh+3)[None,:]; p.grad(['#f3e2b0','#e2c98c','#cfb070'],104,H,8,mask=m); p.tufts(70,['#c9ab6c','#f8ecc8'],116,'dot'); p.tufts(16,['#a89a86','#cfc4b0'],120,'stone'); p.tufts(50,['#4d9a55','#79c06a'],122)
    for x in list(p.r.uniform(0,40,12))+list(p.r.uniform(410,W,14)): h=p.r.uniform(14,30); p.line(x,118,x+p.r.uniform(-3,3),118-h,'#4b8f4d'); p.rect(x-1,118-h,2,6,'#8a5a34')
    p.plats('#f0dca6','#fbeecb','#b8965a',['#6fb35c','#4d9a55']); p.save('lake')
def ridge():
    p=P(12); p.grad(['#e8915a','#f6bd7c','#fde6b8'],0,HZ+4); [p.cloud(*q,'#fff1d6','#f3c79a') for q in((30,24,80),(280,18,60),(370,36,80))]
    p.range_(72,48,110,'#c98f6e','#b1765c',flat=.55); p.range_(84,40,64,'#d9925a','#a9623e',flat=.52)
    for c_,n in((('#a8432c','#c95a34'),18),(('#c98a2a','#e8b23e'),18),(('#b5562c','#dd7a38'),16)): p.pines(91,c_,n,20)
    p.ground(['#dba874','#c08450','#9a6238'],patch='#a97040'); p.tufts(60,['#8d5a36','#e5bd8c'],kind='dot'); p.tufts(34,['#8a6a54','#b8967a'],kind='stone'); p.tufts(60,['#c98a2a','#a8632c','#e0b050']); p.plats('#d8a46c','#ecc592','#8a5632',['#c98a2a','#a8632c']); p.save('ridge')
def cavern():
    p=P(5); p.grad(['#1a1626','#2c2538','#4a3c4c'],0,HZ+10); g=p.noise2(22)*.6+p.noise2(8)*.4
    for t,col in((.5,'#352c42'),(.62,'#43384e')): m=(g>t)&(p.Y<HZ+8); p.a[m]=c(col)
    p.glow(228,HZ-6,130,58,'#d08a4c',.6)
    for _ in range(46):
        x=p.r.uniform(0,W); h=p.r.uniform(10,46)*(1 if abs(x-228)>90 else .5); w=h*.17+2
        for k in range(int(h)): q=w*(1-k/h); p.rect(x-q,k,q*2+1,1,'#120f1c'); p.rect(x-q,k,q*.7+.6,1,'#54465e')
    p.ground(['#6a5a5e','#4d4250','#332b3c'],patch='#5b4d56'); p.tufts(60,['#3b3244','#8a7a78'],kind='stone')
    for x,y,h,co in((26,104,34,('#8a5cf0','#c9a8ff')),(52,112,22,('#4aa8f0','#b8e6ff')),(430,108,38,('#4aa8f0','#b8e6ff')),(404,116,22,('#8a5cf0','#c9a8ff')),(226,96,16,('#8a5cf0','#c9a8ff'))):
        p.glow(x,y-h*.4,h*1.7,h*1.3,co[0],.75)
        for o,k in((-.35,.7),(.35,.8),(0,1)):
            hh=h*k; bx=x+o*h*.5
            for t in range(int(hh)): q=h*.13*min(1,(hh-t)/(hh*.3)); xx=bx+o*t*.35; p.rect(xx-q,y-t,q*2,1,co[0]); p.rect(xx-q,y-t,q,1,co[1])
    p.plats('#7d6c70','#978488','#3a3040'); p.save('cavern')
def hollow():
    p=P(21); p.grad(['#17123a','#3a2a66','#7a5390'],0,HZ+4)
    for _ in range(90): p.rect(p.r.uniform(0,W),p.r.uniform(0,58),1,1,['#ffffff','#b9a8e8'][p.r.integers(2)])
    p.glow(372,28,46,40,'#c8b4f4',.7); p.blob(372,28,16,16,'#f6eeff'); p.blob(367,24,4,3,'#d8c8ee'); p.blob(377,33,3,2,'#d8c8ee')
    p.range_(80,34,90,'#3c2e6a','#33275c'); p.range_(88,24,60,'#2c2150','#251b45')
    p.round_trees(93,('#33225e','#4a3280','#6a4aa6'),26,11,trunk='#1c1430')
    for x,h in((20,34),(66,24),(196,20),(428,38),(392,22)): p.dead(x,112,h,'#150f28')
    for y in range(84,104): p.a[y]=mix(p.a[y],c('#a98cd0'),.32*(1-abs(y-94)/11))
    p.ground(['#5a4a84','#423468','#2a2148'],98,patch='#4a3b74'); p.tufts(150,['#7a62ac','#352a58','#5f8a8a']); 
    for x,y in((52,120),(418,124),(214,104)): p.line(x,y,x,y-18,'#1c1430',2); p.glow(x,y-20,24,20,'#ffb85a',.8); p.rect(x-2,y-24,5,7,'#ffd27a')
    p.plats('#6d5a9c','#8871b8','#30254f',['#8068b4','#4a3b74']); p.save('hollow')
def summit():
    p=P(31); p.grad(['#6fa6dc','#a9d0f0','#eef7fd'],0,HZ+4); p.cloud(20,40,90,'#ffffff','#d5e6f4'); p.cloud(330,30,96,'#ffffff','#d5e6f4')
    p.range_(74,70,86,'#7d93b0','#5f7696',snow='#ffffff',snowd=34); p.range_(86,40,52,'#8ba0ba','#6a80a0',snow='#f6fbff',snowd=22); p.pines(92,('#2f5a5a','#447a74'),40,20,snow='#f2fafe')
    p.ground(['#ffffff','#dfecf8','#b9d0e8'],patch='#cfe0f0'); p.tufts(60,['#a9c2dc','#ffffff'],kind='dot'); p.tufts(20,['#6a7c94','#eef6fc'],kind='stone'); p.plats('#f2f8fe','#ffffff','#9db8d6',['#ffffff','#c9dcee']); p.save('summit')
def cinder():
    p=P(41); p.grad(['#2a0f1c','#6a1f22','#d05a2a'],0,HZ+4); [p.cloud(*q,'#4a2028','#33141e') for q in((10,26,110),(180,16,80),(330,30,120))]
    p.range_(80,36,70,'#4a2430','#3a1a26')
    for y in range(26,92): t=(y-26)/66; w=16+t**1.4*92; p.rect(228-w,y,w*2,1,'#3a1c26'); p.rect(228-w,y,w*.8,1,'#542a30')
    p.glow(228,26,80,36,'#ff8a3a',.95); p.rect(213,25,31,3,'#ffd25a'); 
    for x0,s_ in((220,-.5),(232,.35),(240,.9)):
        x=x0
        for y in range(27,92): x+=s_*.6+p.r.uniform(-.8,.8); p.rect(x-1,y,3,1,'#ff6a2a'); p.rect(x,y,1,1,'#ffd25a')
    p.ground(['#5a3438','#40262e','#2a1822'],90,patch='#4a2c32'); p.tufts(46,['#241420','#6a4246'],kind='stone')
    for _ in range(17):
        x,y=p.r.uniform(0,W),p.r.uniform(96,196); k=(y-80)/110
        for _ in range(int(10+26*k)): p.rect(x,y,2+k*2,1+k,'#ff6a2a'); p.rect(x,y,1+k,1,'#ffd25a'); x+=p.r.uniform(-1,3)*(1+k); y+=p.r.uniform(-.8,.8)
    for x,h in((24,26),(432,30)): p.dead(x,116,h,'#1a0e16')
    p.plats('#6a4448','#835a5a','#2a1620'); p.save('cinder')
def frost():
    p=P(52); p.grad(['#1f4a86','#4a96c4','#c4ecf4'],0,HZ+4)
    for k,(co,y0) in enumerate((('#7af0c8',24),('#9ad0ff',36),('#c4a8ff',16))):
        yy=y0+9*np.sin(np.arange(W)/(38+k*9)+k*2)
        for x in range(W):
            for d in range(18): 
                if BAY[(int(yy[x])+d)%H,x]<.62-d*.034: p.rect(x,yy[x]+d,1,1,co,.6)
    p.range_(78,54,64,'#8fc4e0','#5f98c4',snow='#f4fdff',snowd=26); p.pines(88,('#3a7a94','#5aa0b4'),32,18,snow='#eefbff')
    p.grad(['#e4f7fc','#a9dcf0','#78bce0'],88,H,9)
    for _ in range(34):
        x,y=p.r.uniform(0,W),p.r.uniform(94,198); k=(y-84)/110; a=p.r.uniform(-.5,.5); L=p.r.uniform(8,30)*(k+.3); p.line(x,y,x+L,y+L*a*.5,'#ffffff'); p.line(x+L*.5,y+L*a*.25,x+L*.7,y+L*a*.25+5*k,'#5fa6d0')
    for x,y,h in((22,112,36),(46,118,22),(434,114,40),(408,120,20)):
        for o,k in((-.4,.65),(.4,.75),(0,1)):
            hh=h*k
            for t in range(int(hh)): q=h*.14*min(1,(hh-t)/(hh*.45)); xx=x+o*h*.45+o*t*.3; p.rect(xx-q,y-t,q*2,1,'#6cb8e0'); p.rect(xx-q,y-t,q*.9,1,'#e2f8ff')
    p.plats('#d4f0fa','#ffffff','#6aaad0',['#ffffff','#a9dcf0']); p.save('frost')
def bog():
    p=P(63); p.grad(['#5a6e4a','#8a9a62','#cfd29a'],0,HZ+4); p.range_(82,24,80,'#6a7e50','#5c7048'); p.round_trees(90,('#3a5230','#4f6c3a','#76924c'),30,12,trunk='#33301e')
    for x,h in((18,40),(74,26),(182,22),(274,20),(438,42),(396,28)): p.dead(x,108,h,'#2c2a1c')
    for y in range(78,102): p.a[y]=mix(p.a[y],c('#dfe4b4'),.42*(1-abs(y-90)/13))
    p.ground(['#7c8a4c','#5f6c3a','#444e2c'],96,patch='#6c7a42')
    for cx,cy,rx,ry in((66,132,74,10),(236,150,56,11),(400,150,80,14),(200,112,60,5),(300,188,70,12)):
        p.blob(cx,cy+1,rx+3,ry+2,'#3a4226'); p.blob(cx,cy,rx,ry,'#4a7a6a'); 
        for _ in range(12): p.rect(cx+p.r.uniform(-.8,.6)*rx,cy+p.r.uniform(-.6,.6)*ry,p.r.uniform(4,14),1,['#86b89a','#366254'][p.r.integers(2)])
        for _ in range(4): a,b=cx+p.r.uniform(-.7,.7)*rx,cy+p.r.uniform(-.5,.5)*ry; p.blob(a,b,5,2,'#7fae4a'); p.rect(a,b,3,1,'#4a7a6a')
    p.tufts(130,['#8a9a4c','#3f4a28','#a9b864']); 
    for x in list(p.r.uniform(0,50,10))+list(p.r.uniform(404,W,12)): h=p.r.uniform(16,34); p.line(x,134,x+p.r.uniform(-3,3),134-h,'#5a6c34'); p.rect(x-1,134-h,2,6,'#6a4426')
    p.plats('#8c9a56','#a8b46c','#424c2a',['#a0b058','#5f6c3a']); p.save('bog')
def circuit():
    p=P(77); p.grad(['#0c0a24','#241650','#7a2a86'],0,HZ+4)
    for _ in range(50): p.rect(p.r.uniform(0,W),p.r.uniform(0,40),1,1,'#b8a8f0')
    for lay,(col,hi,mn,mx) in enumerate((('#1c1444','#34246e',20,54),('#120d30','#241a52',10,40))):
        x=-4
        while x<W:
            w=p.r.integers(12,30); h=p.r.integers(mn,mx); y=HZ+2-h; p.rect(x,y,w,h,col); p.rect(x,y,1,h,hi); p.rect(x,y,w,1,['#28e6ff','#ff46dc',hi][p.r.integers(3)])
            for yy in range(y+4,HZ,4):
                for xx in range(x+3,x+w-2,4):
                    if p.r.random()<.42: p.rect(xx,yy,2,2,['#ffe08a','#28e6ff','#ff7ae0'][p.r.integers(3)],.55+.45*lay)
            x+=w+p.r.integers(0,3)
    p.grad(['#3a1c66','#1c1238','#100b24'],HZ,H,9); 
    p.rect(0,HZ,W,2,'#ff46dc')
    for k in range(-16,17): p.line(228+k*13,HZ+2,228+k*74,H,'#28a8d8',1,.6)
    y=HZ+3; st=2.0
    while y<H: p.rect(0,y,W,1,'#28a8d8',.6); y+=st; st*=1.32
    for x in(30,424):
        for s_ in(-1,1): p.line(x+s_*9,112,x+s_*2,40,'#5a5a86',2)
        for yy,q in((54,16),(72,12),(92,9)): p.line(x-q,yy,x+q,yy,'#5a5a86'); p.rect(x-q-1,yy-1,3,3,'#28e6ff'); p.rect(x+q-1,yy-1,3,3,'#ff46dc')
        p.glow(x,38,24,20,'#28e6ff',.8); p.rect(x-2,36,5,5,'#c8fbff')
    for cx,cy,rx,ry in((333,105,76,12.5),(114,198,112,20)): p.blob(cx,cy+2,rx+5,ry+3,'#28e6ff',.35)
    p.disc(333,105,76,12.5,'#3a3568','#4b4684','#28e6ff'); p.disc(114,198,112,20,'#3a3568','#4b4684','#28e6ff'); p.save('circuit')
def peak():
    p=P(88); p.grad(['#140c30','#3c2270','#8a62b8'],0,HZ+4); [p.cloud(*q,'#4a3480','#2c1c56') for q in((0,30,120),(120,18,110),(270,28,100),(350,44,110))]
    for x0,s_ in((96,.5),(392,-.7)):
        x,y=x0,24
        while y<78: nx=x+s_*2+p.r.uniform(-7,7); p.line(x,y,nx,y+7,'#fff6c8',2); p.line(x+2,y,nx+2,y+7,'#b48aff'); x,y=nx,y+7
    p.range_(82,50,60,'#5a4a8c','#453872',snow='#e6dcff',snowd=24); p.ground(['#f0eafc','#c8bce8','#9484c4'],patch='#b4a6dc'); p.tufts(50,['#8a7abc','#ffffff'],kind='dot')
    for x,yb,h,w in((40,116,64,12),(92,100,42,8),(236,98,40,8),(420,116,66,12)):
        p.rect(x-w*.7,yb-3,w*1.4+w*.0+0,4,'#6a5a98'); p.rect(x-w/2,yb-h,w,h-3,'#d8d0ee'); p.rect(x+w*.1,yb-h,w*.4,h-3,'#9a8cc4')
        for k in range(1,4): p.rect(x-w/2+k*w/4,yb-h+4,1,h-9,'#b4a8d8')
        p.rect(x-w*.8,yb-h-4,w*1.6,5,'#ece6fb'); p.rect(x-w*.8,yb-h,w*1.6,1,'#8a7cb8')
    p.plats('#cfc4ec','#e9e2fb','#6a5a9c'); p.save('peak')
def lab():
    p=P(91); p.grad(['#dfe9ee','#eef4f6','#f8fbfb'],0,HZ+8,6); p.rect(0,0,W,6,'#b9c8d0'); p.rect(0,6,W,1,'#8ea2ac')
    p.rect(168,8,120,86,'#3f8f5c'); p.rect(168,8,120,2,'#57ac74'); p.rect(192,18,72,40,'#26333c'); p.rect(195,21,66,34,'#2fb58a'); p.rect(195,21,66,7,'#7ce0bd'); [p.rect(200+k*20,40,15,8,'#a8f0d6') for k in range(3)]
    for x in(20,96,304,380):
        p.rect(x,16,58,40,'#4a5a64'); p.rect(x+2,18,54,36,'#8fd0f0'); p.rect(x+2,40,54,14,'#7cc05a'); p.blob(x+16,40,9,7,'#4f9a45'); p.blob(x+42,41,11,9,'#459042'); p.rect(x+28,18,2,36,'#4a5a64')
    p.rect(0,62,160,32,'#c6d2d8'); p.rect(0,60,160,3,'#f4f8fa'); p.rect(296,62,160,32,'#c6d2d8'); p.rect(296,60,160,3,'#f4f8fa')
    for x in range(8,150,16): p.rect(x,66,13,25,'#dbe4e8'); p.rect(x+5,70,4,1,'#3f8f5c'); p.rect(x+296,66,13,25,'#dbe4e8'); p.rect(x+301,70,4,1,'#3f8f5c')
    for k,(x,co) in enumerate(((20,'#ef7a3a'),(34,'#4a90e8'),(48,'#58b45a'),(110,'#b07ae0'),(322,'#58b45a'),(336,'#f0c040'),(400,'#4a90e8'),(420,'#ef7a3a'))): p.rect(x,50,6,10,'#dff2fa'); p.rect(x,54,6,6,co); p.rect(x+1,48,4,2,'#8ea2ac')
    p.grad(['#d9e2e6','#c2ced4','#a4b4bc'],94,H,8)
    for k in range(-14,15): p.line(228+k*17,94,228+k*70,H,'#97a8b2',1,.7)
    y=96.;st=4.
    while y<H: p.rect(0,y,W,1,'#97a8b2',.7); y+=st; st*=1.35
    p.plats('#5bb07c','#78c896','#3a7a54'); p.save('lab')
def hall():
    p=P(95); p.grad(['#6c6c74','#8c8c94','#a8a8b0'],0,HZ+10,7)
    for y in range(4,90,12):
        p.rect(0,y,W,1,'#78787f')
        for x in range(-10+(y//12%2)*14,W,28): p.rect(x,y,1,12,'#78787f')
    p.rect(0,0,W,8,'#4c4c54'); p.rect(0,8,W,2,'#d8d8de')
    for x in(28,112,200,256,344,428):
        p.rect(x-9,10,18,84,'#cfcfd6'); p.rect(x-9,10,5,84,'#ececf2'); p.rect(x+4,10,5,84,'#a0a0a8'); p.rect(x-12,10,24,5,'#f4f4f8'); p.rect(x-12,88,24,6,'#f4f4f8')
    for x in(70,156,300,386):
        p.rect(x-13,18,26,44,'#ffffff'); p.rect(x-13,18,26,3,'#c8c8d0'); 
        for k in range(8): p.rect(x-13+k*13/8,62+k,26-k*26/8,1,'#ffffff')
        p.blob(x,38,8,8,'#c4c4cc'); p.blob(x,38,5,5,'#ffffff')
    for k,(y,co) in enumerate(((76,'#8a8a92'),(82,'#9a9aa2'),(88,'#aaaab2'))): p.rect(0,y,W,6,co,.9); p.rect(0,y,W,1,'#d0d0d8')
    p.grad(['#e4e4ea','#cacad2','#aaaab4'],94,H,8)
    for k in range(-20,21): p.line(228+k*15,94,228+k*60,H,'#b8b8c0',1,.6)
    for q in(0,1): p.line(110-q,96,-60-q,H,'#ffffff',2); p.line(346+q,96,516+q,H,'#ffffff',2)
    p.rect(0,142,W,3,'#ffffff'); m=np.abs(np.sqrt(((p.X-228)/46.)**2+((p.Y-143)/17.)**2)-1)<.07; p.a[m]=c('#ffffff')
    p.plats('#d6d6de','#f0f0f6','#7c7c86'); p.save('hall')
for f in(meadow,lake,ridge,cavern,hollow,summit,cinder,frost,bog,circuit,peak,lab,hall):
    if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
import glob
fs=[f+'.png' for f in 'meadow lake ridge cavern hollow summit cinder frost bog circuit peak lab hall'.split()]
S=Image.new('RGB',(3*468,5*212),'#000')
for i,f in enumerate(fs): S.paste(Image.open(f).resize((W,H),0),(i%3*468+6,i//3*212+6))
S.save('sheet.png')
