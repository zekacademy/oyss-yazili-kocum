import sys,glob,subprocess,os
from PIL import Image
key,pdf=sys.argv[1],sys.argv[2]
for f in glob.glob(f'preview/S_{key}-*.png'): os.remove(f)
subprocess.run(['pdftoppm','-r','36','-png',pdf,f'preview/S_{key}'],check=True)
fs=sorted(glob.glob(f'preview/S_{key}-*.png')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size; cols=7; rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): s.paste(im,((i%cols)*w,(i//cols)*h))
s.save(f'preview/sheet_{key}.png'); print(len(ims))
