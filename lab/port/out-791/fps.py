import sys,glob
from PIL import Image,ImageChops
F=sorted(glob.glob(sys.argv[1]+'/*.png')); T=[int(f.split('_')[-1][:-4]) for f in F]; I=[Image.open(f).convert('L') for f in F]; w,h=I[0].size; span=(T[-1]-T[0])/1000; B={'u0':(0,0,w//2,h//2),'u1':(w//2,0,w,h//2),'collective':(0,h//2,w//2,h)}
print(len(F),'frames in',round(span,1),'s', {k:round(sum(1 for a,b in zip(I,I[1:]) if max(ImageChops.difference(a.crop(v),b.crop(v)).getextrema())>25)/span,2) for k,v in B.items()},'changed pictures a second')
