# signed distance to the nearest edge -> a chiselled ridge; the flat outline is the mask
import numpy as np,shapely
from final import A1,B1,U
import PIL.Image as I,PIL.ImageDraw as D
def ras(g,f,W,H,x0,y0):
    im=I.new('L',(W*2,H*2));dr=D.Draw(im)
    for p in getattr(g,'geoms',[g]): dr.polygon([((x-x0)*f*2,(y-y0)*f*2) for x,y in p.exterior.coords],fill=255)
    return np.asarray(im.resize((W,H),I.LANCZOS))
pad=20;x0,y0,x1,y1=U([A1,B1]).bounds;x0-=pad;y0-=pad;x1+=pad;y1+=pad
st=1.0;X,Y=np.meshgrid(np.arange(x0,x1,st),np.arange(y0,y1,st));pt=shapely.points(X,Y)
def sd(g): r=shapely.distance(pt,g.boundary);return np.where(shapely.contains(g,pt),r,-r)
a,b=sd(A1),sd(B1)
f=2.4;W,H=round((x1-x0)*f),round((y1-y0)*f)
I.fromarray(ras(U([A1,B1]),f,W,H,x0,y0)).save('mask3d.png')
np.savez('relief.npz',a=a.astype('f4'),b=b.astype('f4'),W=W,H=H);print(a.shape,W,H)
