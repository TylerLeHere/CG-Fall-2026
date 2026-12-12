set -e
cd ~/w && rm -rf u && mkdir u && cd u && unzip -q ../d12.pptx
cd ~/s && python3 conv12.py ~/w/u 12-markup.txt && python3 stage1.py ~/w/u
cd ~/w/u && rm -f ../stage1.pptx && zip -q -r -X ../stage1.pptx '[Content_Types].xml' _rels docProps ppt
cd ~/s && python3 stage2.py ~/w/stage1.pptx ~/w/new12.pptx
cd ~/w && soffice --headless --convert-to pdf new12.pptx >/dev/null 2>&1 && rm -f n-*.png && pdftoppm -r 60 -png new12.pdf n 2>/dev/null
python3 -c "
from PIL import Image
import glob
fs=sorted(glob.glob('/root/w/n-*.png'));a=[Image.open(f) for f in fs];w,h=a[0].size
for k in range(0,len(a),8):
  S=Image.new('RGB',(w*2,h*4),'white')
  for i,x in enumerate(a[k:k+8]): S.paste(x,((i%2)*w,(i//2)*h))
  S.save('/root/w/sheet_%d.png'%(k//8))
"
