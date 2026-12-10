import sys,glob,os
from PIL import Image,ImageDraw
fs=sorted(glob.glob('/home/claude/t9/photos/raw/*'));fs=[f for f in fs if not sys.argv[1:] or os.path.basename(f).split('.')[0] in sys.argv[1:]]
W=1600;cols=5;th=210;cw=W//cols;rows=(len(fs)+cols-1)//cols
sheet=Image.new('RGB',(W,rows*(th+24)),'white');d=ImageDraw.Draw(sheet)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB');sz=im.size;im.thumbnail((cw-8,th));x=(i%cols)*cw;y=(i//cols)*(th+24);sheet.paste(im,(x+4,y));d.text((x+4,y+th+4),os.path.basename(f)+' %dx%d'%sz,fill='black')
sheet.save('/tmp/sheet.jpg',quality=78);print(len(fs))
