# cuts the 3D render out with the flat logo's outline
from PIL import Image as I
r=I.open('raw3d.png').convert('RGB');r.putalpha(I.open('mask3d.png'));r.save('out/Harshblade_Mark_3D.png')
