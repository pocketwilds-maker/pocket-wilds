import sys; sys.argv=['x','none']
src=open('paint.py').read().split("for f in(meadow")[0]
src=src.replace("for cx,cy,rx,ry in((333,105,76,12.5),(114,198,112,20)): p.blob(cx,cy+2,rx+5,ry+3,'#28e6ff',.35)",'pass'); exec(src)
P.disc=lambda *a,**k:None
P.plats=lambda *a,**k:None
off=dict(meadow=94,lake=20,ridge=94,cavern=0,hollow=188,summit=60,cinder=94,frost=0,bog=60,circuit=0)
import os; os.makedirs('/mnt/user-data/outputs/galewild-boxes',exist_ok=True)
def save(s,name):
    x=off[name]; a=s.a[:,x:x+268]; 
    Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((804,600),0).save(f'/mnt/user-data/outputs/galewild-boxes/{name}.png')
P.save=save
for f in(meadow,lake,ridge,cavern,hollow,summit,cinder,frost,bog,circuit): f()
S=Image.new('RGB',(5*410,2*310))
for i,n in enumerate(off): S.paste(Image.open(f'/mnt/user-data/outputs/galewild-boxes/{n}.png').resize((402,300),0),(i%5*410,i//5*310))
S.save('boxsheet.png')
