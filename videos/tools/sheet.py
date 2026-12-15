import sys,glob
from PIL import Image
fs=sys.argv[2:]; ims=[Image.open(f).convert('RGB') for f in fs]; print([i.size for i in ims])
w=300;h=450;sheet=Image.new('RGB',(w*len(ims),h))
for k,i in enumerate(ims): sheet.paste(i.resize((w,h)),(k*w,0))
sheet.save(sys.argv[1])
