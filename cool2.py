import os
import sys
from PIL import Image

def compress(filez):
    ext = os.path.splitext(filez)[1].lower()
    output = filez.replace(ext, f'_snuff_compressed{ext}')
    img = Image.open(filez)
    
    if ext in ['.png']:
        img.save(output, 'PNG', optimize=True, compress_level=9)
        try:
            imgz = img.convert('P', palette=Image.ADAPTIVE, colors=256)
            temp = output + '.temp'
            imgz.save(temp, 'PNG', optimize=True, compress_level=9)
            if os.path.getsize(temp) < os.path.getsize(output):
                os.replace(temp, output)
            else:
                os.remove(temp)
        except:
            pass
    else:
        if img.mode in ['RGBA', 'P']:
            bg = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'RGBA':
                bg.paste(img, mask=img.split()[3])
            else:
                bg.paste(img)
            img = bg
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        img.save(output, 'JPEG', quality=85, optimize=True, progressive=True)

compress(sys.argv[1])
