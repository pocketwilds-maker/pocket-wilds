from PIL import Image
K=(14,8,18);W=(250,250,246);RED=(92,20,28);TG=(214,92,92);TR=(150,214,246)
def L(n):return Image.open(f'/tmp/ex/{n}_n.png').convert('RGBA')
class D:
    def __init__(s,n,skin,sh,brow):s.i=L(n);s.skin=skin;s.sh=sh;s.brow=brow
    def p(s,c,*pts):
        for x,y in pts:s.i.putpixel((x,y),c+(255,))
        return s
    def r(s,c,x0,y0,x1,y1):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):s.i.putpixel((x,y),c+(255,))
        return s
    def rows(s,x,y,art,m):
        for j,row in enumerate(art):
            for i,ch in enumerate(row):
                if ch in m:s.i.putpixel((x+i,y+j),m[ch]+(255,))
        return s
out={}
# ---------------- JUNO ----------------
def juno():
    return D('juno',(253,186,138),(214,122,78),(24,10,14))
def m(d):return {'s':d.skin,'h':d.sh,'k':K,'w':W,'r':RED,'t':TG,'b':d.brow,'T':TR,'l':(255,208,156),'c':(250,142,98),'g':(76,136,98),'d':(46,68,60)}
def jbrowclear(d):return d.r(d.skin,40,18,47,21).r(d.skin,48,18,51,21).p(d.skin,(48,17),(49,17),(50,17))
def jmouthclear(d):return d.r(d.skin,47,34,55,39)
d=jmouthclear(jbrowclear(juno()));M=m(d)           # sad: inner brow up, half-closed eye, small frown, tear
d.rows(40,16,["........bbb","......bbbbb","....bbbbb..","..bbbb.....",".bbb......."],M)
d.rows(41,23,["sssssssss","kkkkkkkkk","kwwwwkdkw","swwwkkdkw","sswwwkgkw","sssskkkks"],M)
d.p(TR,(43,29),(43,30),(43,31),(42,30),(42,31),(42,32),(43,32)).p(W,(42,30))
d.r((214,170,140),55,25,55,26).rows(48,36,["..kkkk.","kk....k","......."],M).r(d.sh,50,38,53,38)
out['juno_sad']=d.i
d=jmouthclear(jbrowclear(juno()));M=m(d)           # angry: brow slants down to nose, gritted teeth
d.rows(39,16,["bbb.........","bbbbbb......","..bbbbbbb...","....bbbbbbb.",".......bbbbb","..........bb"],M)
d.rows(40,22,["ssssssssss",".kkkkkkkkk"],M)
d.rows(47,35,[".kkkkkkk.","kwwwwwwwk","kkhhhhhkk","k.......k"],M)
out['juno_angry']=d.i
d=jmouthclear(jbrowclear(juno()));M=m(d)           # happy: closed smiling eyes, open grin, blush
d.rows(41,16,["...bbbbb..",".bbbbbbbbb","bb......bb"],M)
d.r(d.skin,39,21,51,29).rows(40,23,["...kkkkk..",".kkkkkkkkk","kkk....kkk","k........k"],M)
d.r(d.skin,55,25,58,29).rows(55,25,[".kkk","k..k"],M)
d.rows(41,28,["cc.cc.cc"],M).rows(41,30,[".cc.cc.."],M)
d.rows(46,33,["k.........","kkkkkkkkkk",".kwwwwwwwk",".krrrrrrrk","..krtttrk.","...kkkkk.."],M)
out['juno_happy']=d.i
d=jmouthclear(jbrowclear(juno()));M=m(d)           # shocked: raised brows, wide eye, round mouth
d.rows(41,14,["..bbbbbb..",".bbbbbbbb.","bb......bb"],M).r(d.skin,43,17,49,20)
d.r(d.skin,40,21,50,29).rows(41,21,["..kkkkkk..",".kkkkkkkk.","kkwwwwwwkk","kwwwkkkwwk",".wwwkgkww.",".wwwkkkww.",".hwwwwwwh.","..hhhhhh.."],M)
d.rows(50,34,[".kkk.","krrrk","krrrk","krttk",".kkk."],M)
out['juno_shocked']=d.i
# ---------------- KAI (player art) ----------------
def kai():return D('player',(247,172,116),(200,112,68),(30,14,16))
def kclear(d):
    d.r(d.skin,38,39,47,42);d.r(d.skin,32,26,42,33);return d
KM=lambda d:dict(m(d),g=(96,44,26),d=(50,22,16),l=(255,214,146))
EYE=[".kkkkkkkk.","kkwwwkdkkk",".wwwwkgkw.",".wwwwkdkw.","..wwwkkks."]
d=kclear(kai());M=KM(d)
d.rows(33,24,["......bbbb","....bbbbbb","..bbbbs...","bbbs......"],M)
d.r(d.skin,33,28,41,28).rows(32,29,EYE,M).p(TR,(35,34),(35,35),(34,35),(34,36),(35,36)).p(W,(34,35))
d.rows(40,40,["..kkkk.","kk....k"],M).r(d.sh,42,42,45,42)
out['player_sad']=d.i
d=kclear(kai());M=KM(d)
d.rows(32,24,["bbb........","bbbbbb.....","..bbbbbbb..","....bbbbbbb",".......bbbb"],M).rows(32,28,EYE,M).p(d.brow,(39,28),(40,28),(41,28),(42,28))
d.rows(39,39,[".kkkkkkk.","kwwwwwwwk","kkhhhhhkk","k.......k"],M)
out['player_angry']=d.i
d=kclear(kai());M=KM(d)
d.rows(32,25,["..bbbbbbb.","bbbb..bbbb"],M).rows(32,28,["...kkkkk..",".kkkkkkkkk","kkk....kkk","k........k"],M)
d.r(d.skin,46,29,50,33).rows(46,29,[".kkk.","kk.kk"],M).rows(33,34,["hh.hh.hh"],{'h':(240,136,88)})
d.rows(38,38,["k.........","kkkkkkkkkk",".kwwwwwwwk",".krrrrrrrk","..krtttrk.","...kkkkk.."],M)
out['player_happy']=d.i
d=kclear(kai());M=KM(d)
d.rows(33,23,["..bbbbbb..","bbbbbbbbbb"],M).r(d.skin,33,25,42,26)
d.rows(32,26,["..kkkkkk..",".kkkkkkkk.","kkwwwwwwkk","kwwwkkkwwk",".wwwkgkww.",".wwwkkkww.",".hwwwwwwh.","..hhhhhh.."],M)
d.rows(42,38,[".kkk.","krrrk","krrrk","krttk",".kkk."],M)
out['player_shocked']=d.i
# ---------------- VEX ----------------
def vex():return D('vex',(249,212,180),(206,142,118),(58,46,70))
VM=lambda d:dict(m(d),g=(70,140,214),d=(24,30,60),l=(255,240,214))
def vclear(d):d.r(d.skin,65,30,74,36);d.r(d.skin,64,18,74,26);return d
d=vclear(vex());M=VM(d)                             # angry
d.rows(63,17,["bb..........","bbbbb.......",".bbbbbbb....","...bbbbbbbb.","......bbbbbb",".........bbb"],M)
d.rows(65,21,["kkk.......","kkkkkk....",".wwwwkkkk.",".wwwkggkk.","..wwkggk..","...kkkk..."],M).p(d.sh,(70,19),(72,19),(66,27),(68,28))
d.rows(66,31,[".kkkkkkk.","kwwwwwwwk","kkhhhhhkk","k.......k"],M)
out['vex_angry']=d.i
d=vclear(vex());M=VM(d)                             # shocked
d.rows(64,16,["..bbbbbb..",".bbbbbbbbb","bb......bb"],M)
d.rows(65,20,["..kkkkkk.",".kkkkkkkk","kwwwwwwwk",".wwwkgkw.",".hwwkkkh.","..hhhhh.."],M)
d.rows(68,30,["..kkkk.",".krrrrk","krrrrrk","krrrrrk",".krttk.","..kkk.."],M)
d.p(TR,(63,24),(63,25),(62,25),(63,26),(62,26))
out['vex_shocked']=d.i
d=vclear(vex());M=VM(d)                             # regret
d.rows(64,17,["......bbbb","....bbbbbb","..bbbbb...","bbbb......"],M)
d.rows(65,21,["sssssssss","kkkkkkkkk",".wwwkgkk.","..wwkgk..","...kkk..."],M).r(d.sh,66,27,70,27)
d.rows(67,32,["...kkkk.",".kk....k"],M).r(d.sh,70,34,73,34)
out['vex_sad']=d.i
if __name__=='__main__':
    import os
    names=['juno','juno_sad','juno_angry','juno_happy','juno_shocked','player','player_sad','player_angry','player_happy','player_shocked','vex','vex_angry','vex_shocked','vex_sad']
    S=Image.new('RGB',(5*390,3*300),(24,32,62))
    for i,n in enumerate(names):
        q=out.get(n) or L(n);q.resize((q.width*4,q.height*4),Image.NEAREST).save(f'/tmp/ex/{n}.webp','WEBP',lossless=True,quality=100,method=6)
        z=Image.new('RGBA',q.size,(24,32,62,255));z.alpha_composite(q);S.paste(z.convert('RGB').resize((q.width*4,q.height*4),Image.NEAREST),((i%5)*390,(i//5)*300))
    S.save('/tmp/ex/sheet.png')
