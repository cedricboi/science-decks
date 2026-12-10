import sys,glob,os
from PIL import Image,ImageDraw
d,out=sys.argv[1],sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 4
fs=sorted(glob.glob(d+'/*.png')); tw,th=480,360
rows=(len(fs)+cols-1)//cols; M=Image.new('RGB',(cols*(tw+8),rows*(th+30)),'white'); dr=ImageDraw.Draw(M)
for k,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((tw,th)); x=(k%cols)*(tw+8); y=(k//cols)*(th+30)
    M.paste(im,(x,y+24)); dr.text((x+4,y+6),os.path.basename(f)[:-4],fill='black')
M.save(out); print(out,M.size)
