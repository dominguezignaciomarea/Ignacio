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


import math
from PIL import ImageChops
def ease(p): return 1-(1-p)**3
def punch(im,z,dx=0,dy=0):
    w,h=im.size; cw,ch=w/z,h/z
    x=min(max((w-cw)/2+dx,0),w-cw); y=min(max((h-ch)/2+dy,0),h-ch)
    return im.resize((w,h),Image.BILINEAR,box=(x,y,x+cw,y+ch))
def reader(n,start,N,fit):
    vf=('scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black' if fit
        else 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920')+',fps=30,eq=saturation=1.18:contrast=1.05'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',M+n,'-t',str(N/30+0.5),'-an','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for i in range(N):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
    p.stdout.close(); p.kill(); p.wait()
# segmentos: (frames, generador, leyenda, titulo)
def V(n,start,N=30,cap=None,title=None,fit=False):
    if N>9 and n!='v_63977e6f.mp4': N+=15   # +0,5 s a cada toma de video (no al gancho)
    def g():
        for i,f in enumerate(reader(n,start,N,fit)): yield punch(f,1.0+0.03*i/N)
    return (N,g,cap,title)
def Ph(n,box=None,N=30,cap=None,title=None,mode='fit',way=1):
    def g():
        src=load(n)
        if box: src=src.crop(box)
        if mode=='pan':   # recorrido horizontal a pantalla casi completa
            r=1500/src.height; fg=src.resize((int(src.width*r),1500),Image.LANCZOS)
            bg=ImageEnhance.Brightness(cover(src,W,H).filter(ImageFilter.GaussianBlur(30))).enhance(0.4)
            for i in range(N):
                p=i/max(1,N-1); p=p if way>0 else 1-p
                c=bg.copy(); c.paste(fg,(-int((fg.width-W)*(0.15+0.7*p)),210)); yield c
        else:
            bg=ImageEnhance.Brightness(cover(src,W,H).filter(ImageFilter.GaussianBlur(25))).enhance(0.45)
            r=min(W*1.04/src.width,1600/src.height); fg=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS)
            for i in range(N):
                p=i/max(1,N-1); z=1.0+0.10*p
                im=fg.resize((int(fg.width*z),int(fg.height*z)),Image.BILINEAR)
                c=bg.copy(); c.paste(im,((W-im.width)//2,(H-im.height)//2)); yield c
    return (N,g,cap,title)
def Pl(n,N=9,ang=0,title=None):
    def g():
        src=load(n); r=min(940/src.width,1500/src.height)
        fg=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS).convert('RGBA')
        bg=ImageEnhance.Brightness(cover(src,W,H).filter(ImageFilter.GaussianBlur(20))).enhance(0.45)
        for i in range(N):
            p=ease(min(1,(i+1)/6)); z=1.3-0.3*p
            im=fg.resize((int(fg.width*z),int(fg.height*z)),Image.BILINEAR).rotate(ang*(2-p),resample=Image.BILINEAR,expand=True)
            c=bg.copy(); c.paste(im,((W-im.width)//2,(H-im.height)//2),im); yield c
    return (N,g,None,title)

# textos cinéticos
def textlayer(text,size,bg=GREEN):
    f=F(RH,size); d0=ImageDraw.Draw(Image.new('L',(1,1)))
    lines=wrap(d0,text,f,940); lh=int(size*1.22)
    L=Image.new('RGBA',(W,lh*len(lines)+40),(0,0,0,0)); d=ImageDraw.Draw(L); y=20
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f); col=bg if i%2==0 else (255,255,255)
        d.rectangle([W/2-tw/2-28,y,W/2+tw/2+28,y+lh-6],fill=col+(255,))
        d.text((W/2,y+lh/2-4),l,font=f,fill=(255,255,255) if i%2==0 else (0,0,0),anchor='mm'); y+=lh
    return L
def caplayer(text):
    f=F(PB,54); L=Image.new('RGBA',(W,110),(0,0,0,0)); d=ImageDraw.Draw(L)
    tw=d.textlength(text,font=f); d.polygon([(0,0),(tw+110,0),(tw+70,104),(0,104)],fill=GREEN+(235,))
    d.text((40,52),text,font=f,fill=(255,255,255),anchor='lm'); return L

# transiciones
paper=load('c11_cop31.png'); paper=footer.crop((0,footer.height-230,W,footer.height))
pm=paper.convert('L').point(lambda v:255 if v>150 else 0)
# borde de papel sin el logo
edge=footer.crop((0,footer.height-260,330,footer.height))
edge=Image.new('RGB',(W,260)); 
for k,x in enumerate(range(0,W,330)):
    t=footer.crop((0,footer.height-260,330,footer.height))
    edge.paste(t.transpose(Image.FLIP_LEFT_RIGHT) if k%2 else t,(x,0))
em=edge.convert('L').point(lambda v:255 if v>150 else 0)
PH=1700
panel=Image.new('RGBA',(W,PH),(0,0,0,0))
panel.paste(GREEN+(255,),(0,200,W,PH-200))
panel.paste(edge,(0,0),em); panel.paste(GREEN+(255,),(0,252,W,262))
panel.paste(edge.transpose(Image.FLIP_TOP_BOTTOM),(0,PH-260),em.transpose(Image.FLIP_TOP_BOTTOM))
ImageDraw.Draw(panel).rectangle([0,250,W,PH-250],fill=GREEN+(255,))
def hblur(im,k):
    if k<2: return im
    return im.resize((max(1,W//int(k)),H),Image.BOX).resize((W,H),Image.BILINEAR)
def trans(kind,a,b,p):
    if kind=='whip':
        x=int(ease(p)*W); c=Image.new('RGB',(W,H)); c.paste(a,(-x,0)); c.paste(b,(W-x,0))
        return hblur(c,1+38*math.sin(math.pi*p))
    if kind=='zoom':
        if p<0.5: return punch(a,1+1.4*p)
        return punch(b,1+1.4*(1-p))
    if kind=='flash': return Image.blend(b,Image.new('RGB',(W,H),(255,255,255)),max(0,1-p*1.4))
    if kind=='paper':
        c=(a if p<0.5 else b).copy(); y=int(H-(H+PH)*p); c.paste(panel,(0,y),panel); return c
    if kind=='glitch':
        r,g,bl=b.split(); o=int(70*(1-p))
        c=Image.merge('RGB',(ImageChops.offset(r,o,0),g,ImageChops.offset(bl,-o,0)))
        if p<0.6:
            for y in range(120,H,430):
                c.paste(c.crop((0,y,W,y+90)),(o*2 if (y//430)%2 else -o*2,y))
        return c
TL=dict(whip=7,zoom=7,flash=4,paper=14,glitch=6)

F1='v_163ff1ed.mp4'; GL='v_63977e6f.mp4'; EX='v_c33aeee7.mp4'; MA='v_dbce4631.mp4'; CO='v_6f74006a.mp4'; PR='v_44b4945b.mp4'
R1='v_60b2e547.mp4'; R2='v_94ebb0ff.mp4'; JG='v_8cec80b9.mp4'
def outro2(N=135):
    AM=(255,214,61); VB=(27,94,32)
    def pennants(d,y):
        cols=[AM,(41,171,226),(255,255,255),(236,72,120),GREEN,(255,140,40)]; n=12
        yy=lambda u: y+240*(u/W)*(1-u/W)
        d.line([(i,yy(i)) for i in range(0,W+1,20)],fill=(255,255,255),width=5)
        for i in range(n):
            x=i*W/n; d.polygon([(x+4,yy(x+4)),(x+W/n-4,yy(x+W/n-4)),(x+W/n/2,yy(x+W/n/2)+78)],fill=cols[i%6])
    blocks=[]
    for text,bg,fg,ang,yc in [('\u00a1ORGANIZADXS',GREEN,(255,255,255),2,480),('DEFENDEMOS',(255,255,255),(0,0,0),-2,685),('EL FUTURO!',VB,(255,255,255),2,890)]:
        d0=ImageDraw.Draw(Image.new('L',(1,1))); size=126
        while d0.textlength(text,font=F(RH,size))>940: size-=4
        f=F(RH,size); tw=int(d0.textlength(text,font=f)); h=int(size*1.3)
        L=Image.new('RGBA',(tw+70,h),bg+(255,)); ImageDraw.Draw(L).text(((tw+70)/2,h/2-4),text,font=f,fill=fg,anchor='mm')
        blocks.append((L.rotate(ang,expand=True,resample=Image.BICUBIC),yc))
    g=Image.new('L',(W,H),0); gd=ImageDraw.Draw(g)
    for y in range(1100,H): gd.line([(0,y),(W,y)],fill=min(215,int((y-1100)*0.6)))
    paper=footer.crop((0,footer.height-260,W,footer.height)); pmask=paper.convert('L').point(lambda v:255 if v>8 else 0)
    def gen():
        for i,c in enumerate(reader(MA,3,N,False)):
            c=punch(ImageEnhance.Color(c).enhance(1.35),1.0+0.08*i/N)
            d=ImageDraw.Draw(c); pennants(d,int(-200+260*ease(min(1,(i+1)/14))))
            for k,(L,yc) in enumerate(blocks):
                t=i-4-k*7
                if t<0: continue
                z=2.2-1.2*ease(min(1,(t+1)/7)); im=L.resize((int(L.width*z),int(L.height*z)),Image.BILINEAR)
                c.paste(im,((W-im.width)//2,yc-im.height//2),im)
            c.paste((0,0,0),(0,0),g)
            if i>30:
                d=ImageDraw.Draw(c); center(d,1450,'\u00a1Seguimos en 2027!',F(PB,66)); center(d,1545,'@ute.ambiente',F(PB,54))
            c.paste(paper,(0,H-260),pmask)
            yield c
    return (N,gen,None,None)
SEG=[
 # gancho
 V(MA,5,9),V(F1,23.8,9),V(EX,8.5,9),V(GL,2.2,9),V(PR,5,9),V(F1,0.8,9),V(CO,2,9),V(MA,13,9),
 V(MA,9,60,title='UTE AMBIENTE 2026'),
 # en la calle
 V(EX,0.2,30,title='EN LAS CALLES'),V(MA,4,30),V(EX,2.6,24),V(EX,6.2,24),V(EX,9.0,30),
 V(EX,12.4,24),V(EX,14.6,24),Ph('n5.jpg',N=42),V(CO,0.8,45),V(MA,17,24),
 V(GL,0.0,81),V(GL,3.0,48),V(GL,7.2,45),Ph('n7.jpg',N=39,mode='pan'),Ph('n8.jpg',N=39),Ph('n9.jpg',N=36),V(PR,3,30),Ph('n1.jpg',N=30),Ph('n2.jpg',N=30),V(GL,13.0,39),V(GL,17.0,48),V(GL,19.6,45),V('w2.mp4',0.2,39),V('w2.mp4',5.8,30),V('w2.mp4',12.4,36),V('w2.mp4',14.8,39),V('w2.mp4',18.2,30),V('w2.mp4',21.6,39),V('w2.mp4',27.9,27),V(GL,26.0,45),V(GL,29.0,45),V(GL,31.2,45),V(GL,33.8,45),V(GL,37.8,45),V(PR,12,30),V(GL,39.8,45),V(GL,42.6,54),V(GL,58.2,54),
 Ph('f1_casa.png',(20,555,1062,1062),30),
 # comunidad
 V(F1,0.6,36,title='EN TALLERES Y FORMACIONES'),V(F1,2.6,24),V(JG,1.2,30),V(F1,7.4,30),Ph('n12.jpg',N=36),Ph('n13.png',N=39),Ph('f3_taller.png',N=36,mode='pan'),
 V(F1,10.6,30),V(F1,16.4,24),Ph('f4_chicos.png',N=36,mode='pan',way=-1),Ph('n11.jpg',N=30),V(F1,23.8,30),
 V(F1,27.2,24),Ph('n10.jpg',N=30),Ph('t1.png',N=42,mode='pan'),V(F1,37.0,30),
 # aulas y formacion
 Ph('f6_escuela.png',N=45),
 Ph('n3.jpg',N=33),Ph('n4.jpg',N=39),Ph('t2.png',N=39),Ph('t4.png',N=39),Ph('t3.png',N=45),Ph('t5.png',N=45),Ph('t6.png',N=45),Pl('t7.jpg',42,0),Ph('f2_jornada.png',(5,270,505,559),24),Ph('f2_jornada.png',(380,0,878,268),24),
 Ph('f2_jornada.png',(508,270,1080,559),24),Ph('f1_casa.png',(20,0,650,553),30),Ph('f1_casa.png',(652,0,1062,553),30),Ph('f5_equipo.png',N=30),
 # medios
 V(R1,3.6,36,title='EN LA RADIO'),V(R2,0.1,36),V(R1,4.8,30),
 V('v_ensen.mp4',3.4,30),V('v_ensen.mp4',43.4,30),V('v_ensen.mp4',61.0,30),V('v_ensen.mp4',106.4,30),
 # campañas en rafaga
 V('v_carla.mp4',2.0,45,fit=True),V('v_carla.mp4',44.0,30,fit=True),V('v_carla.mp4',116.0,45,fit=True),
 Pl('c01_planifiquemos.png',15,-4,title='EN CADA DEBATE'),Pl('c03_malvinas.png',12,4),V('w1.mp4',0.5,39,fit=True),Pl('n6.jpg',36,-3),Pl('c04_audiencia.png',9,-4),Pl('c05_feria.png',9,4),
 Pl('c06_crisis.png',9,-4),Pl('c07_semana.png',9,4),Pl('c08_reciclado.png',9,-4),Pl('c09_julio.png',9,4),Pl('c10_extranjerizacion.png',9,-4),Pl('c11_cop31.png',24,0),
 outro2()]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-preset','medium','-crf','23','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',S+'/UTE_AMBIENTE_resumen_2026_dinamico.mp4'],stdin=subprocess.PIPE)
cycle=['whip','zoom','glitch','whip','flash','zoom']
exec(open(S+'/work/deco.py').read())
tex=footer.crop((0,footer.height-55,W,footer.height))
lx=(int(398*W/1080),footer.height-290,int(682*W/1080),footer.height)
logo=footer.crop(lx).convert('RGBA'); logo.putalpha(fm.crop((lx[0],fm.height-290,lx[2],fm.height))); logo=logo
_h=logo.convert('HSV').load(); _al=logo.getchannel('A'); _ap=_al.load()
for _x in range(logo.width):
    for _y in range(logo.height):
        if _h[_x,_y][1]<60 and _h[_x,_y][2]>75: _ap[_x,_y]=0
_xs=[x for x in range(logo.width) for y in range(logo.height) if _h[x,y][1]>150 and _h[x,y][2]>110 and _ap[x,y]]
_d=ImageDraw.Draw(_al); _d.rectangle([0,0,min(_xs)-30,logo.height],fill=0); _d.rectangle([max(_xs)+30,0,logo.width,logo.height],fill=0)
logo.putalpha(_al); logo=logo.crop(_al.getbbox())
_b=Image.new('RGBA',(600,600),(0,0,0,0)); ImageDraw.Draw(_b).ellipse([0,0,599,599],fill=(255,255,255,255))
_l=logo.resize((int(470*logo.width/max(logo.size)),int(470*logo.height/max(logo.size))),Image.LANCZOS)
_b.alpha_composite(_l,((600-_l.width)//2,(600-_l.height)//2)); logo=_b.resize((136,136),Image.LANCZOS)
# tramos de cada bloque para la barra de progreso
starts=[i for i,x in enumerate(SEG) if x[3] in INFO]; bounds=starts+[len(SEG)-1]
lens=[sum(SEG[j][0] for j in range(bounds[b],bounds[b+1])) for b in range(4)]
sec=-1; secf=0; card=None
prev=None; ci=0; sheet=[]; total=0; title_layer=None; title_left=0; title_age=0; title_text=None
for k,(N,g,cap,title) in enumerate(SEG):
    hook=N<=9
    if title: kind='paper' if k>8 else 'flash'
    elif hook: kind='flash' if k%2==0 else 'glitch'
    else: kind=cycle[ci%len(cycle)]; ci+=1
    cl=caplayer(cap) if cap else None
    if title:
        title_text=title; title_age=0
        if title in INFO:
            card=Card(title,RH,tex); sec=INFO[title][0]; secf=0; title_left=0
        else:
            title_layer=textlayer(title,128); title_left=60
    last=None
    for i,fr in enumerate(g()):
        c=fr
        if i==0 and k==0: pass
        L=TL[kind]
        if prev is not None and i<L and N>=9: c=trans(kind,prev,c,(i+1)/(L+1))
        elif not title and i<8 and not hook: c=punch(c,1+0.10*(1-ease(i/8)))
        clean=c; c=c.copy()
        if cl:
            x=int(-W*(1-ease(min(1,i/7)))); c.paste(cl,(x,1430),cl)
        if title_left>0:
            p=ease(min(1,(title_age+1)/8)); z=2.4-1.4*p
            T2=title_layer.resize((int(title_layer.width*z),int(title_layer.height*z)),Image.BILINEAR)
            sh=int(14*math.sin(title_age*2.6)*max(0,1-title_age/16))
            c.paste(T2,((W-T2.width)//2+sh,800-T2.height//2),T2)
            title_age+=1; title_left-=1
        if sec>=0 and k<len(SEG)-1:
            hud(c,sec,min(1,secf/lens[sec]),logo)
            if card:
                card.draw(c,secf,48)
                if secf>=47: card=None
            secf+=1
        ff.stdin.write(c.tobytes()); total+=1; last=clean
        if total%36==0: sheet.append(c.resize((135,240)))
    prev=last
ff.stdin.close(); ff.wait()
s=Image.new('RGB',(135*10,240*((len(sheet)+9)//10)),'white')
for i,im in enumerate(sheet): s.paste(im,((i%10)*135,(i//10)*240))
s.save(S+'/work/frames2.jpg'); print('rc',ff.returncode,total/30)
