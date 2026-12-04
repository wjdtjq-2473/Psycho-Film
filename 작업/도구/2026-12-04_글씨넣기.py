import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/tmp/claude-0/-home-user-Psycho-Film/564ebc46-756f-59cc-bb31-38939c547878/scratchpad/fonts/npm/'
PF=F+'fontsource-playfair-display-5.3.0/package/files/playfair-display-latin-%s-%s.woff'
CG=F+'fontsource-cormorant-garamond-5.3.0/package/files/cormorant-garamond-latin-%s-%s.woff'
PS=F+'fontsource-pinyon-script-5.3.0/package/files/pinyon-script-latin-400-normal.woff'
src, out, W, H, mode = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
s = W/1280
img = Image.open(src).convert('RGB').resize((W,H), Image.LANCZOS)
# soft dark gradient at bottom and a little at top so cream text reads
grad = Image.new('L',(1,H))
for y in range(H):
    t = y/H
    a = 0
    if t>0.45: a = int(175*((t-0.45)/0.55)**1.3)
    if t<0.14: a = int(110*(1-t/0.14))
    grad.putpixel((0,y),a)
grad = grad.resize((W,H))
img = Image.composite(Image.new('RGB',(W,H),(12,8,10)), img, grad)
layer = Image.new('RGBA',(W,H),(0,0,0,0)); d = ImageDraw.Draw(layer)
cream=(246,236,218,255)
def spaced(text, font, y, spacing, fill):
    ws=[d.textlength(c,font=font) for c in text]; tot=sum(ws)+spacing*(len(text)-1)
    x=(W-tot)/2
    for c,w in zip(text,ws): d.text((x,y),c,font=font,fill=fill); x+=w+spacing
def center(text,font,y,fill):
    w=d.textlength(text,font=font); d.text(((W-w)/2,y),text,font=font,fill=fill)
spaced("TURTLE'S JAZZ CLUB  ·  CHRISTMAS PLAYLIST", ImageFont.truetype(CG%('600','normal'),int(19*s)), int(22*s), int(7*s), cream)
if mode=='thumb':
    center("swing jazz", ImageFont.truetype(PS,int(40*s)), int(505*s), (232,208,170,255))
    center("Merry Swing Christmas", ImageFont.truetype(PF%('600','normal'),int(74*s)), int(548*s), cream)
    tl="DRAGGING THE TREE INSIDE, PINE SCENT SWING, UNTANGLING THE LIGHTS, GOLDEN STAR SWING, ONE MORE COOKIE SHUFFLE,"
    tl2="UGLY SWEATER STRUT, KNOCK AT THE FRONT DOOR, TURTLE'S HOLIDAY JUMP, COCOA WITH EXTRA MARSHMALLOWS, GLOW ACROSS THE SNOWFIELD"
    f=ImageFont.truetype(CG%('600','normal'),int(12*s))
    spaced(tl,f,int(652*s),int(1.2*s),(236,226,208,235)); spaced(tl2,f,int(670*s),int(1.2*s),(236,226,208,235))
else:  # video background: title a bit higher, leave room for turtle line at bottom
    center("swing jazz", ImageFont.truetype(PS,int(34*s)), int(520*s), (232,208,170,255))
    center("Merry Swing Christmas", ImageFont.truetype(PF%('600','normal'),int(60*s)), int(556*s), cream)
sh = layer.split()[3].filter(ImageFilter.GaussianBlur(4*s))
shadow = Image.new('RGBA',(W,H),(0,0,0,0)); shadow.putalpha(sh.point(lambda v:int(v*0.6)))
img = img.convert('RGBA'); img.alpha_composite(shadow); img.alpha_composite(layer)
img.convert('RGB').save(out, quality=93)
