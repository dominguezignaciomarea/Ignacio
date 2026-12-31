import sys, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S=sys.argv[1]; M=S+'/media/'; W,H,FPS=1080,1920,30
RH=glob.glob(S+'/work/**/red-hat-display-latin-900-normal.woff2',recursive=True)[0]
PB=glob.glob(S+'/work/**/poppins-latin-700-normal.woff2',recursive=True)[0]
GREEN=(75,174,79)
F=lambda p,s:ImageFont.truetype(p,s)
def load(n): return Image.open(M+n).convert('RGB')
def cover(im,w,h):
    r=max(w/im.width,h/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x,y=(im.width-w)//2,(im.height-h)//2; return im.crop((x,y,x+w,y+h))
def zoom(im,z):
    w,h=im.size; cw,ch=w/z,h/z
    return im.resize((w,h),Image.BICUBIC,box=((w-cw)/2,(h-ch)/2,(w+cw)/2,(h+ch)/2))
def wrap(d,text,font,maxw):
    lines=[]
    for para in text.split('\n'):
        cur=''
        for word in para.split():
            t=(cur+' '+word).strip()
            if d.textlength(t,font=font)<=maxw or not cur: cur=t
            else: lines.append(cur); cur=word
        lines.append(cur)
    return lines
def center(d,y,text,font,fill=(255,255,255),lh=1.12,maxw=940):
    for l in wrap(d,text,font,maxw):
        d.text((W/2,y),l,font=font,fill=fill,anchor='ma'); y+=int(font.size*lh)
    return y
# footer: papel rasgado + logo, tomado de la placa COP31
footer=load('c11_cop31.png'); footer=footer.crop((0,1050,footer.width,footer.height))
footer=footer.resize((W,int(footer.height*W/footer.width)),Image.LANCZOS)
# recorte: solo papel (corrida clara de 25 px o mas) y logo
g=footer.convert('L').load(); fw,fh=footer.size
fm=Image.new('L',footer.size,0); md=ImageDraw.Draw(fm)
for x in range(fw):
    run=0
    for y in range(fh):
        run=run+1 if g[x,y]>150 else 0
        if run==25: md.line([(x,y-24),(x,fh)],fill=255); break
k=W/1080
hsv=footer.convert('HSV')
lm=Image.new('L',footer.size,0); lp=lm.load(); hp=hsv.load()
for x in range(int(398*k),int(682*k)):
    for y in range(int(16*k),fh):
        _,sa,v=hp[x,y]
        if (sa>110 and v>90) or g[x,y]>165: lp[x,y]=255
lm=lm.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
out=lm.copy(); ImageDraw.floodfill(out,(0,0),128)
lm=out.point(lambda v:0 if v==128 else 255)
fm.paste(255,(0,0),lm)
fm=fm.filter(ImageFilter.GaussianBlur(0.8))
black=Image.new('RGB',footer.size,(0,0,0)); black.paste(footer,(0,0),fm); footer=black
def add_footer(c): c.paste(footer,(0,H-footer.height),fm)

def photo(n,caption):
    src=load(n)
    bg=ImageEnhance.Brightness(cover(src,W,H).filter(ImageFilter.GaussianBlur(30))).enhance(0.35)
    r=min(W/src.width,1350/src.height); fg=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS)
    y=max(230,(H-fg.height)//2-70)
    band=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(band); f=F(PB,52)
    lines=wrap(d,caption,f,920); by=min(y+fg.height+40,1560); bh=len(lines)*68+46
    d.rectangle([0,by,W,by+bh],fill=GREEN+(215,))
    center(d,by+22,caption,f,lh=1.3,maxw=920)
    def frame(t):
        c=bg.copy(); c.paste(zoom(fg,1+0.07*t),((W-fg.width)//2,y)); c.paste(band,(0,0),band); return c
    return frame
def placa(n):
    src=load(n); r=min(W/src.width,1640/src.height)
    fg=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS)
    bg=ImageEnhance.Brightness(cover(src,W,H).filter(ImageFilter.GaussianBlur(40))).enhance(0.25)
    def frame(t):
        z=0.955+0.045*t; im=fg.resize((int(fg.width*z),int(fg.height*z)),Image.BICUBIC)
        c=bg.copy(); c.paste(im,((W-im.width)//2,(H-im.height)//2)); return c
    return frame
def section(num,title):
    base=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(base)
    f=F(RH,128); lines=wrap(d,title,f,940); y=780-len(lines)*70
    d.rectangle([W/2-70,y-70,W/2+70,y-56],fill=GREEN)
    center(d,y,title,f,lh=1.12)
    add_footer(base)
    return lambda t:base
clip=[]
p=subprocess.run(['ffmpeg','-v','error','-i',M+'reel1.mp4','-vf','scale=1080:1920,fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
for i in range(len(p)//(W*H*3)): clip.append(p[i*W*H*3:(i+1)*W*H*3])
def title(dur):
    def frame(t):
        i=min(int(t*dur*FPS),len(clip)-1)
        c=ImageEnhance.Brightness(Image.frombytes('RGB',(W,H),clip[i])).enhance(0.32); d=ImageDraw.Draw(c)
        center(d,430,'UTE AMBIENTE',F(RH,118))
        center(d,590,'2026',F(RH,330),fill=GREEN)
        center(d,1010,'UN AÑO EN DEFENSA\nDEL AMBIENTE',F(RH,82))
        add_footer(c); return c
    return frame
def outro():
    base=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(base)
    y=center(d,330,'SE DISCUTE EL CLIMA, SE DECIDE EL FUTURO',F(RH,108))
    d.rectangle([W/2-70,y+40,W/2+70,y+54],fill=GREEN)
    y=center(d,y+110,'Seguimos en 2027',F(PB,62))
    center(d,y+20,'@ute.ambiente',F(PB,52),fill=GREEN)
    add_footer(base); return lambda t:base

T=[(3.6,title(3.6)),
 (1.5,section(1,'EN LAS AULAS')),(1.8,placa('c01_planifiquemos.png')),(2.8,photo('f6_escuela.png','¿Qué podemos hacer desde nuestro lugar?')),(2.3,photo('f5_equipo.png','Construimos educación ambiental')),(1.8,placa('c03_malvinas.png')),(1.8,placa('c07_semana.png')),
 (1.5,section(2,'EN DEFENSA DEL TERRITORIO')),(1.8,placa('c02_soberania.png')),(1.8,placa('c04_audiencia.png')),(1.8,placa('c10_extranjerizacion.png')),
 (1.5,section(3,'NOS ENCONTRAMOS')),(2.8,photo('f1_casa.png','Debatimos y nos organizamos')),(2.8,photo('f2_jornada.png','Jornadas de formación docente')),(1.8,placa('c05_feria.png')),(2.5,photo('f3_taller.png','Talleres abiertos a la comunidad')),(2.5,photo('f4_chicos.png','Las infancias, protagonistas')),
 (1.5,section(4,'FRENTE A LA CRISIS AMBIENTAL')),(1.8,placa('c06_crisis.png')),(1.8,placa('c08_reciclado.png')),(1.8,placa('c09_julio.png')),(1.8,placa('c11_cop31.png')),
 (4.5,outro())]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',S+'/UTE_AMBIENTE_resumen_2026.mp4'],stdin=subprocess.PIPE)
X=9; prev=None; sheet=[]
for dur,fn in T:
    n=int(dur*FPS)
    for i in range(n):
        c=fn(i/max(1,n-1))
        if prev is not None and i<X: c=Image.blend(prev,c,(i+1)/(X+1))
        ff.stdin.write(c.tobytes())
        if i==n//2: sheet.append(c.resize((216,384)))
    prev=c.copy()
ff.stdin.close(); ff.wait()
s=Image.new('RGB',(216*8,384*((len(sheet)+7)//8)),'white')
for i,im in enumerate(sheet): s.paste(im,((i%8)*216,(i//8)*384))
s.save(S+'/work/frames.jpg'); print('rc',ff.returncode)
