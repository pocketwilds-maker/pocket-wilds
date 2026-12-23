import sys,glob,os
from PIL import Image,ImageFilter
P='/home/claude/pocket-wilds/sprites/people/'
def base(n,frac=.62):
    a=Image.open(P+n+'_full.png').convert('RGBA');a=a.crop(a.getbbox());w,h=round(a.width/2),round(a.height/2)
    al=a.getchannel('A').resize((w,h),Image.BOX).point(lambda v:255 if v>=128 else 0)
    bg=Image.new('RGBA',a.size,(14,8,18,255));bg.alpha_composite(a)
    s=bg.convert('RGB').resize((w,h),Image.BOX).filter(ImageFilter.UnsharpMask(.7,45,0))
    s=s.quantize(26,method=Image.Quantize.MAXCOVERAGE,kmeans=4,dither=Image.Dither.NONE).convert('RGB').convert('RGBA');s.putalpha(al)
    return s.crop((0,0,w,round(h*frac)))
K=(12,6,14)
C={'juno':dict(sk=(247,190,148),sh=(214,146,108),br=(118,26,30),L=24,R=38,t=27,b=32,box=[(20,26,27,33),(21,24,27,25),(37,27,41,33),(36,28,36,33)],hair=[],bl=24,m=(31,35),rb=0),
   'player':dict(sk=(238,168,120),sh=(196,116,76),br=(30,20,18),L=21,R=34,t=28,b=34,box=[(17,27,23,34),(32,27,38,34)],bl=26,m=(28,38),rb=1),
   'vex':dict(sk=(245,203,176),sh=(206,150,126),br=(122,112,138),L=22,R=36,t=26,b=31,box=[(18,26,24,31),(21,24,24,25),(34,22,38,25),(34,26,39,31)],bl=23,m=(29,34),rb=1)}
def ex(n,mood):
    c=C[n];im=base(n);px=im.load();w,h=im.size
    def r(col,x0,y0,x1,y1):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):px[x,y]=col+(255,)
    sk,sh,br,L,R,t,b=(c[k] for k in('sk','sh','br','L','R','t','b'));mx,my=c['m']
    for bx in c['box']:r(sk,*bx)
    for s,x in((1,L),(-1,R)):   # s=1: nose is to the right of this eye
        brow=s==1 or c['rb'];y=c['bl']
        def bp(pts):
            if brow:
                for o,dy in pts:r(br,x+o*s,y+dy,x+o*s,y+dy)
        if mood=='sad':
            r(K,x-1,t+2,x+1,b);r(sk,x-1,t+2,x-1,t+2) if s==1 else r(sk,x+1,t+2,x+1,t+2)
            r(sh,x-2,b+1,x+2,b+1);bp([(-3,2),(-2,2),(-2,1),(-1,1),(-1,2),(0,1),(0,0),(1,0),(1,1),(2,0),(2,-1)])
        elif mood=='angry':
            r(K,x-1,t+1,x+1,b);r(K,x-3*s,t,x-3*s,t);r(K,min(x-2*s,x),t,max(x-2*s,x),t);r(K,min(x,x+2*s),t+1,max(x,x+2*s),t+1)
            bp([(-3,0),(-2,0),(-1,1),(0,1),(1,2),(2,2),(3,3),(0,2),(1,3)])
        elif mood=='happy':
            m=(t+b)//2;r(K,x-1,m-1,x+1,m-1);r(K,x-2,m,x-2,m+1);r(K,x+2,m,x+2,m+1);r(K,x-1,m,x-1,m);r(K,x+1,m,x+1,m)
            bp([(-3,1),(-2,1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(2,1)])
        elif mood=='shocked':
            r(K,x-1,t+1,x,b-1);bp([(-3,0),(-2,0),(-2,-1),(-1,-1),(0,-1),(1,-1),(2,-1),(2,0)])
        elif mood=='regret':
            r(K,x-2,b-1,x+2,b-1);r(K,x-2*s,b,x-2*s,b) ;bp([(-3,2),(-2,2),(-2,1),(-1,1),(0,1),(1,1),(1,0),(2,0)])
    if mood=='sad':r(sh,mx-1,my,mx+1,my);r(sh,mx-2,my+1,mx-2,my+1);r(sh,mx+2,my+1,mx+2,my+1)
    if mood=='angry':r(K,mx-1,my,mx+2,my)
    if mood=='happy':r(K,mx-2,my,mx+2,my);r(K,mx-3,my-1,mx-3,my-1);r(K,mx+3,my-1,mx+3,my-1);r((150,44,48),mx-1,my+1,mx+1,my+1)
    if mood=='shocked':r(K,mx,my-1,mx+1,my+1)
    if mood=='regret':r(sh,mx-1,my,mx+2,my)
    return im
MOODS={'juno':['sad','angry','happy','shocked'],'player':['sad','angry','happy','shocked'],'vex':['regret','angry','shocked']}
def sheet(ims,cols,S,f):
    cw=max(i.width for i in ims)*S+10;ch=max(i.height for i in ims)*S+10
    W=Image.new('RGBA',(cols*cw,-(-len(ims)//cols)*ch),(24,32,62,255))
    for k,i in enumerate(ims):q=i.resize((i.width*S,i.height*S),Image.NEAREST);W.alpha_composite(q,((k%cols)*cw,(k//cols)*ch))
    W.convert('RGB').save(f)
if __name__=='__main__':
    L=[]
    for n,ms in MOODS.items():
        L.append(base(n));L+=[ex(n,m) for m in ms]
    sheet(L,5,6,'/tmp/ex/sheet2.png')
    names=[os.path.basename(f)[:-9] for f in sorted(glob.glob(P+'*_full.png'))];print(names)
    sheet([base(n) for n in names],8,4,'/tmp/ex/cast2.png')

    O=sys.argv[1] if len(sys.argv)>1 else None
    if O:
        def sv(i,n):i.resize((i.width*4,i.height*4),Image.NEAREST).save(f'{O}/{n}.webp','WEBP',lossless=True,quality=100,method=6)
        for n in names:sv(base(n),n)
        for n,ms in MOODS.items():
            for m in ms:sv(ex(n,m),n+'_'+('sad' if m=='regret' else m))
