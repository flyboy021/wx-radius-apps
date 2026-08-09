from PIL import Image, ImageDraw, ImageFont
import os, glob
SRC="screenshots"; OUT="final"; os.makedirs(OUT, exist_ok=True)
W,H = 1206, 2412
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG ="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
files=sorted(glob.glob(os.path.join(SRC,"*.png")))   # chronological
# sorted idx: 0 national,1 list,2 taf+atis,3 plain,4 radar-popup,5 map50,6 route
shots = [
 (5,"Weather all around you","Color-coded  VFR · MVFR · IFR · LIFR","#ffffff"),
 (3,"Read it in plain English","For new pilots — Raw→Plain,  kt→mph,  °C→°F","#ffd23f"),
 (6,"Weather along your route","Every station, departure to destination","#ffffff"),
 (2,"METAR, TAF & ATIS — decoded","A NOW marker keeps you in the forecast","#ffffff"),
 (4,"Live radar on the map","Tap any airport for the full picture","#ffffff"),
 (1,"Scan the whole area fast","Nearest IFR flagged automatically","#ffffff"),
]
def bg():
    top=(11,15,22); bot=(20,28,40); img=Image.new("RGB",(W,H)); px=img.load()
    for y in range(H):
        t=y/H; c=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3))
        for x in range(W): px[x,y]=c
    return img
def fit(draw,text,path,maxw,start,mins=32):
    s=start
    while s>mins:
        f=ImageFont.truetype(path,s)
        if draw.textlength(text,font=f)<=maxw: return f
        s-=2
    return ImageFont.truetype(path,mins)
def rounded(im,rad):
    m=Image.new("L",im.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,im.size[0]-1,im.size[1]-1],radius=rad,fill=255)
    im=im.convert("RGBA"); im.putalpha(m); return im
for i,(si,head,sub,acc) in enumerate(shots,1):
    canvas=bg(); d=ImageDraw.Draw(canvas)
    hf=fit(d,head,BOLD,W-110,64); sf=fit(d,sub,REG,W-110,38)
    d.text((W/2,150),head,font=hf,fill="#ffffff",anchor="mm")
    d.text((W/2,236),sub,font=sf,fill=acc,anchor="mm")
    ss=Image.open(files[si]); ss=ss.crop((0,74,ss.width,ss.height))
    rt=320; rh=H-rt-56; scale=rh/ss.height; nw=int(ss.width*scale)
    ss=ss.resize((nw,rh),Image.LANCZOS); ss=rounded(ss,40); x=(W-nw)//2
    bd=Image.new("RGBA",(nw+4,rh+4),(0,0,0,0)); ImageDraw.Draw(bd).rounded_rectangle([0,0,nw+3,rh+3],radius=42,outline=(255,255,255,45),width=2)
    canvas.paste(bd,(x-2,rt-2),bd); canvas.paste(ss,(x,rt),ss)
    canvas.save(os.path.join(OUT,f"{i:02d}_shot.png"))
    print(f"{i:02d}  {head}")
print("done")
