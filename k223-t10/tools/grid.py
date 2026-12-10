# Contact sheet of screenshots. Usage: python3 grid.py OUT.jpg cols files...
import sys,os
from PIL import Image,ImageDraw
out,cols=sys.argv[1],int(sys.argv[2]);fs=sys.argv[3:]
W=2000;cw=W//cols;ims=[Image.open(f).convert('RGB') for f in fs];r=ims[0].size[1]/ims[0].size[0];th=int((cw-6)*r)
rows=(len(fs)+cols-1)//cols;sh=Image.new('RGB',(W,rows*(th+18)),'white');d=ImageDraw.Draw(sh)
for i,(f,im) in enumerate(zip(fs,ims)):
    im=im.resize((cw-6,th));x=(i%cols)*cw;y=(i//cols)*(th+18);sh.paste(im,(x+3,y));d.text((x+3,y+th+2),os.path.basename(f),fill='black')
sh.save(out,quality=80)
