import os,sys,subprocess
from r2 import *
OUT=sys.argv[1] if len(sys.argv)>1 else 'out';os.makedirs(OUT,exist_ok=True)
BONE,EMB,BG='#ece6db','#e8452c','#0b0a09'
def mk(g=20,grow=0):
    a=P([(455,20),(440,520),(165,980),(215,440)]);b=P([(865,20),(850,520),(575,980),(625,440)]);c=P([(0,770),(480,400),(1040,215),(610,590)])
    if grow: a,b,c=[x.buffer(grow,join_style=2,mitre_limit=3) for x in (a,b,c)]
    return U([gap(a,c,g),gap(b,c,g)]),c
A1,B1=mk();As,Bs=mk(34,16)
W,_=word(cut=False)
def place(gs,x,y,h):
    u=U(gs);x0,y0,x1,y1=u.bounds;s=h/(y1-y0)
    return [A.affine_transform(g,[s,0,0,s,x-x0*s,y-y0*s]) for g in gs],(x1-x0)*s
def doc(parts,w,h,bg=None):
    r=f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}">{r}'+''.join(f'<path fill="{c}" fill-rule="evenodd" d="{d(g)}"/>' for g,c in parts)+'</svg>'
S={}
(m1,m2),mw=place([A1,B1],0,0,1000)
(h1,h2),hw=place([A1,B1],0,0,1000);(t,),tw=place([W],hw+190,275,450)
ww=3000;(t2,),_=place([W],0,0,450);tw2=t2.bounds[2]
(s1,s2),sw=place([A1,B1],0,0,1500);s1,s2=[A.translate(g,(tw2-sw)/2,0) for g in(s1,s2)];t2=A.translate(t2,0,1740)
for tag,c1,c2 in(('Colour',BONE,EMB),('Colour_for_light',BG,EMB),('White',*['#ffffff']*2),('Black',*['#000000']*2)):
    S[f'Harshblade_Mark_{tag}']=(doc([(m1,c1),(m2,c2)],mw,1000),mw,1000,2000)
    S[f'Harshblade_Logo_Wide_{tag}']=(doc([(h1,c1),(h2,c2),(t,c1)],hw+190+tw,1000),hw+190+tw,1000,3200)
    S[f'Harshblade_Logo_Stacked_{tag}']=(doc([(s1,c1),(s2,c2),(t2,c1)],tw2,2190),tw2,2190,2600)
def sq(a,b,frac,n=1000):
    # centred on the smallest circle around the mark, so a round crop is even
    from shapely import minimum_bounding_circle as mc, minimum_bounding_radius as mr
    u=U([a,b]);p=mc(u).centroid;s=n/2*frac/mr(u)
    return [A.affine_transform(g,[s,0,0,s,n/2-p.x*s,n/2-p.y*s]) for g in(a,b)]
p=sq(A1,B1,.78);S['Harshblade_Profile_Picture']=(doc([(p[0],BONE),(p[1],EMB)],1000,1000,BG),1000,1000,2048)
p=sq(As,Bs,1.0);S['Harshblade_Small_Icon']=(doc([(p[0],BONE),(p[1],EMB)],1000,1000,BG),1000,1000,512)
if __name__=='__main__':
    import json
    for n,(s,w,h,px) in S.items(): open(f'{OUT}/{n}.svg','w').write(s)
    json.dump({n:[w,h,px] for n,(s,w,h,px) in S.items()},open('final.json','w'))
