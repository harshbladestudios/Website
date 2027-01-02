import marks
from marks import *
M.clear()
def bl(x0,x1,yt,yb,s=1,d=170): # single-edge blade post, tip on the side s
    return P([(x0,yt+(d if s>0 else 0)),(x1,yt+(0 if s>0 else d)),(x1,yb),(x0,yb)])
# --- slashes
a=P([(455,20),(440,520),(165,980),(215,440)]); b=P([(865,20),(850,520),(575,980),(625,440)])
c=P([(0,770),(480,400),(1040,215),(610,590)])
M['6A. Heavier']=(U([gap(a,c,20),gap(b,c,20)]),c)
a=P([(400,10),(420,560),(235,990),(200,400)]); b=P([(780,10),(800,560),(615,990),(580,400)])
c=P([(-30,700),(470,425),(1050,300),(560,575)])
M['6B. Steeper']=(U([gap(a,c,20),gap(b,c,20)]),c)
# --- mix: right slash snapped by the red one
a=P([(455,20),(440,520),(165,980),(215,440)]); b=P([(850,40),(850,520),(575,980),(625,440)])
c=P([(0,790),(480,425),(1060,265),(610,615)])
q=sorted(gap(b,c,20).geoms,key=lambda g:g.centroid.y)
t=A.translate(A.rotate(q[0],20,origin='centroid'),75,-45)
M['6C. Slash that breaks']=(U([gap(a,c,20),gap(t,c,20),q[-1]]),c)
# --- broken blade
def broken(x0,x1,crack,ang,dx,dy,skew=0,chip=None,bar=(560,715),lx=(150,360),barpoly=None):
    l=bl(*lx,60,930); r=bl(x0,x1,60,930)
    z=P(crack+[(crack[-1][0],-50),(crack[0][0],-50)])
    top=r.intersection(z); bot=r.difference(z)
    f=A.translate(A.rotate(top,ang,origin='centroid'),dx,dy)
    bb=barpoly or P([(lx[1]-2,bar[0]),(x0+2,bar[0]),(x0+2,bar[1]),(lx[1]-2,bar[1])])
    fr=U([f]+([chip] if chip else []))
    g=U([l,bot,bb]).buffer(0)
    if skew: g,fr=sh(g,skew),sh(fr,skew)
    return g,fr
ck=[(560,505),(700,425),(745,462),(900,350)]
M['7A. Clean snap']=broken(620,830,ck,8,38,-34)
M['7B. Slanted snap']=broken(620,830,ck,8,42,-34,.2,barpoly=P([(358,660),(622,560),(622,705),(358,805)]))
ch=P([(900,470),(985,425),(950,525)])
M['7C. Snap and shard']=broken(620,830,[(560,540),(690,500),(735,395),(900,360)],13,72,-84,.12,ch)
# mix: heavy blades, the red slash is the bar and has snapped the right one
l=sh(bl(130,350,60,930),.2); r=sh(bl(600,820,60,930),.2)
c=P([(-20,800),(440,450),(1120,215),(640,610)])
q=sorted(gap(r,c,22).geoms,key=lambda g:g.centroid.y)
t=A.translate(A.rotate(q[0],14,origin='centroid'),62,-62)
M['Mix of 6 and 7']=(U([gap(l,c,22),gap(t,c,22),q[-1]]),c)
# --- lettering: hand-cut, 100 units high
def pl(*p): return P(p)
w=25
G={}
G['H']=(U([pl((0,8),(w,0),(w,100),(0,100)),pl((57,0),(82,8),(82,100),(57,100)),box(20,40,62,62)]),82)
G['A']=(pl((32,0),(62,0),(94,100),(67,100),(61,80),(33,80),(27,100),(0,100)).difference(pl((47,28),(55,59),(39,59))),94)
G['R']=(pl((0,0),(66,0),(82,16),(82,48),(68,61),(86,100),(57,100),(43,65),(w,65),(w,100),(0,100)).difference(box(w,21,57,45)),86)
G['S']=(pl((15,0),(80,0),(74,22),(w,22),(w,38),(66,38),(80,52),(80,86),(66,100),(0,100),(6,78),(55,78),(55,61),(14,61),(0,47),(0,15)),80)
G['B']=(pl((0,0),(64,0),(78,14),(78,38),(70,48),(82,58),(82,86),(68,100),(0,100)).difference(box(w,20,54,40)).difference(box(w,59,57,80)),82)
G['L']=(pl((0,0),(w,0),(w,78),(68,78),(62,100),(0,100)),68)
G['D']=(pl((0,0),(60,0),(84,24),(84,76),(60,100),(0,100)).difference(pl((w,22),(50,22),(59,32),(59,68),(50,78),(w,78))),84)
G['E']=(pl((0,0),(72,0),(66,22),(w,22),(w,39),(62,39),(57,60),(w,60),(w,78),(72,78),(66,100),(0,100)),72)
def word(t='HARSHBLADE',tr=13,k=.14,cut=True):
    x=0;o=[]
    kern={'LA':-10,'AR':-4,'AD':-4,'HA':-4}
    for i,ch in enumerate(t):
        g,wd=G[ch];o.append(A.translate(g,x,0));x+=wd+tr+kern.get(t[i:i+2],0)
    W=A.affine_transform(U(o),[1,-k,0,1,k*100,0])
    red=None
    if cut: # one slice through the name; the top half has slid along it
        x0,y0,x1,y1=W.bounds
        up=P([(x0-50,76),(x1+50,30),(x1+50,-90),(x0-50,-90)])
        W=U([A.translate(W.intersection(up),7,-4),W.difference(up)])
    return W,red
def wsvg(h,cut=True,c1='#ece6db',c2='#e8452c'):
    W,r=word(cut=cut);x0,y0,x1,y1=(U([W,r]) if r else W).bounds
    return f'<svg height="{h}" viewBox="{x0} {y0} {x1-x0} {y1-y0}"><path fill-rule="evenodd" d="{d(W)}" fill="{c1}"/></svg>'
