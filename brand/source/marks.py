from shapely.geometry import Polygon as P, LineString, box
from shapely.ops import unary_union as U
from shapely import affinity as A
import math
def sh(g,k=.16): return A.affine_transform(g,[1,-k,0,1,k*500,0])
def gap(g,b,w=24): return g.difference(b.buffer(w,join_style=2,mitre_limit=6))
M={}

# 1 The Cut
L=sh(P([(150,175),(345,110),(345,890),(150,825)]))
R=sh(P([(605,175),(800,110),(800,825),(605,890)]))
B=P([(262,700),(300,545),(1010,175),(905,425)])
M['The Cut']=(U([gap(L,B,24),gap(R,B,24)]),B)
# 2 Broken H
B2=P([(345,655),(366,520),(1010,175),(905,410)])
ps=sorted(gap(R,B2,22).geoms,key=lambda g:g.centroid.y)
top=A.translate(A.rotate(ps[0],17,origin='centroid'),50,-38)
M['Broken H']=(U([gap(L,B2,0),gap(top,B2,22),ps[-1]]),B2)
# 3 Hooked H
L3=P([(185,250),(390,100),(390,820),(440,900),(165,900),(215,820),(215,400),(95,455)])
R3=P([(640,175),(815,100),(815,900),(640,825)])
B3=P([(390,430),(830,430),(1010,560),(390,560)])
M['Hooked H']=(U([L3,gap(R3,B3,26)]),B3)
# 4 Two Blades
W=P([(270,60),(405,250),(345,650),(195,650),(135,250)])
G=P([(212,690),(328,690),(345,930),(270,975),(195,930)])
D=P([(760,25),(840,190),(800,830),(760,975),(720,830),(680,190)])
C=P([(363,530),(383,395),(705,395),(714,530)])
M['Two Blades']=(U([W,G,gap(C,D,22)]),D)
# 5 Hidden Blade
sl=P([(120,150),(880,80),(880,850),(120,920)])
M['Hidden Blade']=(sl.difference(P([(405,0),(610,0),(610,395),(405,610)])).difference(P([(390,1000),(595,1000),(595,565),(390,780)])),None)
# 6 Three Slashes
a=P([(470,40),(425,560),(190,970),(262,430)])
b=P([(860,40),(795,560),(560,970),(652,430)])
c=P([(30,745),(520,425),(1010,255),(590,565)])
M['Three Slashes']=(U([gap(a,c,20),gap(b,c,20)]),c)
# 7 Broken Blade
l=P([(170,270),(375,70),(375,920),(170,920)])
full=P([(625,920),(625,70),(830,270),(830,920)])
crack=LineString([(560,500),(690,400),(735,490),(900,330)]).buffer(3)
z=P([(560,500),(690,400),(735,490),(900,330),(900,0),(560,0)])
f=A.translate(A.rotate(full.intersection(z),15,origin=(725,300)),62,-52)
r=full.difference(z)
M['Broken Blade']=(U([l,r,P([(374,580),(626,580),(626,725),(374,725)])]),f)
# 8 Mask
h=P([(130,230),(405,70),(430,370),(570,370),(595,70),(870,230),(835,660),(700,890),(590,945),(570,650),(430,650),(410,945),(300,890),(165,660)])
e=P([(60,360),(500,505),(940,360),(820,530),(500,610),(180,530)])
M['Mask']=(gap(h,e,22),e)
def d(g):
    if g is None: return ''
    gs=getattr(g,'geoms',[g]);o=''
    for p in gs:
        for r in [p.exterior,*p.interiors]: o+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(r.coords)[:-1])+'Z'
    return o
def svg(n,size,c1='#ece6db',c2='#e8452c',pad=0):
    a,b=M[n];g=U([x for x in (a,b) if x]);x0,y0,x1,y1=g.bounds
    s=max(x1-x0,y1-y0)*(1+pad);cx,cy=(x0+x1)/2,(y0+y1)/2
    return f'<svg width="{size}" height="{size}" viewBox="{cx-s/2:.1f} {cy-s/2:.1f} {s:.1f} {s:.1f}"><path fill-rule="evenodd" d="{d(a)}" fill="{c1}"/><path fill-rule="evenodd" d="{d(b)}" fill="{c2}"/></svg>'
