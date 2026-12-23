import sys,glob,os
from collections import Counter
from PIL import Image,ImageFilter
P=os.environ.get('PPL','sprites/people/')
# Portrait = head and shoulders of the battle sprite at its true pixel size.
def base(n,frac=.62):
    a=Image.open(P+n+'_full.png').convert('RGBA');a=a.crop(a.getbbox());w,h=round(a.width/2),round(a.height/2)
    al=a.getchannel('A').resize((w,h),Image.BOX).point(lambda v:255 if v>=128 else 0)
    bg=Image.new('RGBA',a.size,(14,8,18,255));bg.alpha_composite(a)
    s=bg.convert('RGB').resize((w,h),Image.BOX).filter(ImageFilter.UnsharpMask(.7,45,0))
    s=s.quantize(26,method=Image.Quantize.MAXCOVERAGE,kmeans=4,dither=Image.Dither.NONE).convert('RGB').convert('RGBA');s.putalpha(al)
    return s.crop((0,0,w,round(h*frac)))
# eyes: (x0,x1) dark block without soft edges, t..b rows, lash length; brow: box of the sprite's own brow pixels; m: mouth centre
F={'fern':dict(L=(20,22),R=(34,36),t=29,b=34,lash=2,m=(28,37)),
 'marina':dict(L=(30,32),R=(43,45),t=29,b=34,lash=2,m=(38,37)),
 'basalt':dict(L=(19,21),R=(33,35),t=25,b=30,lash=2,m=(28,33)),
 'nyx':dict(L=(22,25),R=(36,39),t=28,b=33,lash=1,m=(31,36)),
 'gale':dict(L=(23,26),R=(37,40),t=27,b=32,lash=0,m=(32,35)),
 'ash':dict(L=(21,23),R=(35,38),t=30,b=35,lash=1,m=(29,38)),
 'rime':dict(L=(26,28),R=(40,42),t=24,b=29,lash=2,m=(34,33)),
 'vela':dict(L=(23,25),R=(36,38),t=28,b=33,lash=2,m=(31,36)),
 'juno':dict(L=(23,25),R=(37,39),t=27,b=32,lash=0,m=(31,36),brow=[(1,20,27,24,26)]),
 'player':dict(L=(20,22),R=(33,35),t=29,b=34,lash=2,m=(28,37)),
 'vex':dict(L=(21,23),R=(35,37),t=26,b=31,lash=2,m=(29,34),brow=[(1,22,26,22,23),(-1,34,38,22,23)])}
class Face:
    def __init__(s,n):
        s.f=F[n];s.im=base(n);s.p=s.im.load();s.o=s.im.copy().load();f=s.f
        c=Counter(s.p[x,y][:3] for x in range(f['L'][1]+3,f['R'][0]-2) for y in range(f['t'],f['b']+1));s.sk=c.most_common(1)[0][0]
        s.K=s.p[f['L'][0]+1,f['t']+2][:3]
        s.rim=tuple((a*2+b)//3 for a,b in zip(s.sk,s.K));s.deep=tuple((a+b*2)//3 for a,b in zip(s.sk,s.K))
    def d(s,c,x,y):s.p[x,y]=c+(255,)
    def r(s,c,x0,y0,x1,y1):
        for y in range(y0,y1+1):
            for x in range(min(x0,x1),max(x0,x1)+1):s.d(c,x,y)
    def eye(s,side,mode):
        f=s.f;x0,x1=f[side];t,b=f['t'],f['b'];out=-1 if side=='L' else 1;inn=-out
        ox=x0 if out<0 else x1;ix=x1 if out<0 else x0;w=x1-x0+1
        lash=[(ox+out*k,t+j) for k in range(1,f['lash']+1) for j in(-0,)]
        clr=lambda y0,y1:s.r(s.sk,x0-1,y0,x1+1,y1)
        if mode=='pleased':                       # lower lid pushes up, lash and top of the eye stay
            clr(b-1,b+1);s.r(s.rim,x0,b-1,x1,b-1)
        elif mode=='happy':                       # eye squeezed shut in a smile, same weight as the open eye
            clr(t,b+1)
            for x,y in lash:s.d(s.sk,x,y)
            m=t+2;s.r(s.K,x0,m,x1,m);s.r(s.K,x0-1,m+1,x0,m+1);s.r(s.K,x1,m+1,x1+1,m+1);s.d(s.K,x0-1,m+2);s.d(s.K,x1+1,m+2);s.r(s.rim,x0+1,m+1,x1-1,m+1)
        elif mode=='rest':                        # calm closed eye: the upper lid comes down with its lash
            clr(t,b+1)
            for x,y in lash:s.d(s.sk,x,y)
            m=b-1;s.r(s.K,x0-1,m,x1+1,m);s.r(s.rim,x0,m+1,x1,m+1);s.d(s.K,ox+out,m-1)
        elif mode=='sad':                         # upper lid droops toward the outside
            for x,y in lash:s.d(s.sk,x,y)
            for x in range(x0-1,x1+2):
                k=abs(x-ix) if (x-ix)*out>=0 else 0
                cut=1+min(2,k)
                for y in range(t,t+cut):s.d(s.sk,x,y)
                if x0<=x<=x1:s.d(s.deep,x,t+cut)
        elif mode=='angry':                       # upper lid pressed down toward the nose, lash stays
            for x in range(x0-1,x1+2):
                k=abs(x-ox) if (x-ox)*inn>=0 else 0
                cut=min(3,k)
                for y in range(t,t+cut):s.d(s.sk,x,y)
            for k in range(0,w+1):s.d(s.K,ox+inn*k,t+min(3,k))
        elif mode=='wide':                        # lids pulled back: the pupil looks smaller
            clr(t,t);clr(b,b+1)
            for x,y in lash:s.d(s.sk,x,y)
            for y in range(t,b+1):s.d(s.sk,x0-1,y);s.d(s.sk,x1+1,y)
            if w>2:s.r(s.rim,ox,t+1,ox,b-1)
        elif mode=='down':                        # heavy lid, looking at the floor
            clr(t,b-2)
            for x,y in lash:s.d(s.sk,x,y)
            s.r(s.K,x0-1,b-2,x1+1,b-2);s.d(s.deep,ox+out,b-1)
    def brow(s,lift):                             # move the sprite's own brow pixels, column by column
        for sd,x0,x1,y0,y1 in s.f.get('brow',[]):
            px=[(x,y,s.o[x,y][:3]) for x in range(x0,x1+1) for y in range(y0,y1+1)]
            px=[q for q in px if sum(abs(a-b) for a,b in zip(q[2],s.sk))>60]
            for x,y,_ in px:s.d(s.sk,x,y)
            for x,y,c in px:
                u=(x-x0)/(x1-x0) if sd>0 else (x1-x)/(x1-x0)   # 0 outside, 1 near the nose
                s.d(c,x,y+round(lift(u)))
    def mouth(s,kind):
        x,y=s.f['m'];c=tuple(int(v*k) for v,k in zip(s.sk,(.50,.36,.34)))
        if kind=='smile':s.r(c,x-1,y+1,x+1,y+1);s.d(c,x-2,y);s.d(c,x+2,y)
        if kind=='grin':s.r(c,x-2,y,x+2,y);s.r(c,x-1,y+1,x+1,y+1)
        if kind=='smirk':s.r(c,x-1,y+1,x+1,y+1);s.d(c,x+2,y)
        if kind=='frown':s.r(c,x-1,y,x+1,y);s.d(c,x-2,y+1);s.d(c,x+2,y+1)
        if kind=='flat':s.r(c,x-1,y,x+1,y)
        if kind=='open':s.r(c,x-1,y,x,y+1)
MOOD={'happy':('happy','happy','grin',lambda u:-1),'sad':('sad','sad','frown',lambda u:round(1-3*u)),'angry':('angry','angry','flat',lambda u:round(-1+2*u)),
 'shocked':('wide','wide','open',lambda u:-2),'regret':('down','down','flat',lambda u:0 if u>.5 else 1),'proud':('pleased','pleased','smile',lambda u:0),'calm':('rest','rest','smile',lambda u:0),'wink':('pleased','happy','smirk',lambda u:0)}
WANT={'juno':['sad','angry','happy','shocked'],'player':['sad','angry','happy','shocked'],'vex':['regret','angry','shocked'],
 'fern':['happy'],'marina':['happy'],'basalt':['proud'],'nyx':['calm'],'gale':['happy'],'ash':['proud'],'rime':['calm'],'vela':['wink']}
SAVE={'regret':'sad','proud':'win','calm':'win','wink':'win'}
def ex(n,mood):
    q=Face(n);l,r,m,b=MOOD[mood];q.brow(b);q.eye('L',l);q.eye('R',r);q.mouth(m);return q.im
def sheet(ims,cols,S,f):
    cw=max(i.width for i in ims)*S+10;ch=max(i.height for i in ims)*S+10
    W=Image.new('RGB',(cols*cw,-(-len(ims)//cols)*ch),(24,32,62))
    for k,i in enumerate(ims):q=i.resize((i.width*S,i.height*S),Image.NEAREST);W.paste(q,((k%cols)*cw,(k//cols)*ch),q)
    W.save(f)
if __name__=='__main__':
    if len(sys.argv)>1:
        O=sys.argv[1];sv=lambda i,n:i.resize((i.width*4,i.height*4),Image.NEAREST).save(f'{O}/{n}.webp','WEBP',lossless=True,quality=100,method=6)
        for f in glob.glob(P+'*_full.png'):n=os.path.basename(f)[:-9];sv(base(n),n)
        for n,ms in WANT.items():
            for m in ms:sv(ex(n,m),n+'_'+('win' if n in('fern','marina','gale') else SAVE.get(m,m)))
    else:
        L=[]
        for n in('juno','player','vex'):L+=[base(n)]+[ex(n,m) for m in WANT[n]]
        sheet(L,5,6,'/tmp/s3.png')
        L=[]
        for n in('fern','marina','basalt','nyx','gale','ash','rime','vela'):L+=[base(n),ex(n,WANT[n][0])]
        sheet(L,4,6,'/tmp/w3.png')
