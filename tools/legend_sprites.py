import sys,numpy as np,cv2
from PIL import Image
def key(im):
    a=np.array(im.convert('RGB')).astype(int);R,G,B=a[...,0],a[...,1],a[...,2]
    bg=(R>200)&(B>200)&(G<70)
    return a.astype(np.uint8),~bg
def split(a,m):
    w=m.shape[1];n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4)
    L=np.zeros_like(m);Rr=np.zeros_like(m)
    col=m[:,w//2-70:w//2+70].sum(0);cut=w//2-70+int(col.argmin())
    for i in range(1,n):
        if s[i,4]<40:continue
        big=s[i,0]<cut-60 and s[i,0]+s[i,2]>cut+60
        g=l==i
        if big:L[:,:cut]|=g[:,:cut];Rr[:,cut:]|=g[:,cut:]
        elif c[i][0]<cut:L|=g
        else:Rr|=g
    return L,Rr,cut
def small(a,m,size=94,cell=96):
    y,x=np.where(m);y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1
    a=a[y0:y1,x0:x1].astype(np.float32);k=m[y0:y1,x0:x1].astype(np.float32)
    s=size/max(k.shape);W,H=max(1,round(k.shape[1]*s)),max(1,round(k.shape[0]*s))
    al=cv2.resize(k,(W,H),interpolation=cv2.INTER_AREA);c=cv2.resize(a*k[...,None],(W,H),interpolation=cv2.INTER_AREA)/np.maximum(al,1e-3)[...,None]
    on=al>.45;c=np.clip(c,0,255)
    # crisp: a touch of sharpening, then a small palette
    bl=cv2.GaussianBlur(c*on[...,None],(0,0),1)/np.maximum(cv2.GaussianBlur(on.astype(np.float32),(0,0),1),.05)[...,None]
    c=np.clip(c+(c-bl)*.55,0,255)
    # dark outline on the border pixels
    er=cv2.erode(np.pad(on.astype(np.uint8),1),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))[1:-1,1:-1]>0
    edge=on&~er;lum=c.mean(-1,keepdims=True);c=np.where(edge[...,None],c*np.minimum(1,55/np.maximum(lum,1)),c)
    im=Image.fromarray(np.dstack([c.astype(np.uint8),(on*255).astype(np.uint8)]))
    rgb=im
    o=Image.new('RGBA',(cell,cell));o.alpha_composite(rgb,((cell-W)//2,cell-1-H));return o
if __name__=='__main__':
    for f,n in zip(sys.argv[1::2],sys.argv[2::2]):
        a,m=key(Image.open(f));l,r,cut=split(a,m);print(n,'cut',cut,m[:,cut].sum())
        small(a,l).save(f'out/{n}_f.png');small(a,r).save(f'out/{n}_b.png')
