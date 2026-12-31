import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
AM=(255,214,61); CEL=(41,171,226); VB=(27,94,32); ROSA=(236,72,120)
INFO={'EN LAS CALLES':(0,'megafono'),'EN TALLERES Y FORMACIONES':(1,'lapiz'),'EN LA RADIO':(2,'mic'),'EN CADA DEBATE':(3,'globos')}
def leaf(size,col):
    S=size*3; L=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(L)
    pts=[]; 
    for i in range(41):
        t=i/40; pts.append((S*t, S/2-math.sin(math.pi*t)**0.8*S*0.24))
    for i in range(40,-1,-1):
        t=i/40; pts.append((S*t, S/2+math.sin(math.pi*t)**0.8*S*0.24))
    d.polygon(pts,fill=col+(255,))
    d.line([(0,S/2),(S*0.9,S/2)],fill=(255,255,255,210),width=max(2,S//45))
    for k in (0.25,0.45,0.65):
        d.line([(S*k,S/2),(S*(k+0.14),S*0.36)],fill=(255,255,255,170),width=max(2,S//70))
        d.line([(S*k,S/2),(S*(k+0.14),S*0.64)],fill=(255,255,255,170),width=max(2,S//70))
    return L.resize((size,size),Image.LANCZOS)
def icon(kind,size=190):
    S=600; L=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(L); W_=(255,255,255,255)
    d.ellipse([0,0,S-1,S-1],fill=W_); d.ellipse([22,22,S-23,S-23],fill=(75,174,79,255))
    if kind=='megafono':
        d.polygon([(170,260),(380,150),(380,430),(170,340)],fill=W_); d.rounded_rectangle([120,250,190,350],20,fill=W_)
        d.polygon([(200,340),(260,350),(290,460),(230,460)],fill=W_)
        for r in (50,100): d.arc([380-r,290-r,380+r,290+r],-45,45,fill=W_,width=24)
    elif kind=='lapiz':
        d.polygon([(170,430),(200,330),(370,160),(440,230),(270,400)],fill=W_); d.polygon([(170,430),(200,330),(270,400)],fill=AM+(255,))
        d.polygon([(385,145),(415,115),(485,185),(455,215)],fill=W_)
    elif kind=='mic':
        d.rounded_rectangle([240,130,360,350],60,fill=W_); d.arc([195,210,405,410],0,180,fill=W_,width=26)
        d.line([(300,410),(300,475)],fill=W_,width=26); d.line([(235,475),(365,475)],fill=W_,width=26)
        for r in (135,185): 
            d.arc([300-r,240-r,300+r,240+r],150,210,fill=W_,width=18); d.arc([300-r,240-r,300+r,240+r],-30,30,fill=W_,width=18)
    else:
        d.rounded_rectangle([110,150,390,330],50,fill=W_); d.polygon([(160,310),(150,400),(240,320)],fill=W_)
        d.rounded_rectangle([260,280,500,430],50,fill=AM+(255,),outline=(75,174,79,255),width=14); d.polygon([(440,420),(465,490),(380,425)],fill=AM+(255,))
        for x in (190,250,310): d.ellipse([x-18,222,x+18,258],fill=(75,174,79,255))
    return L.resize((size,size),Image.LANCZOS)
class Card:
    def __init__(s,title,font,paper):
        s.n,kind=INFO[title]; rnd=random.Random(s.n+4)
        words=title.split(); d0=ImageDraw.Draw(Image.new('L',(1,1)))
        lines=[words[0]+' '+words[1], ' '.join(words[2:])] if title!='EN TALLERES Y FORMACIONES' else ['EN TALLERES','Y FORMACIONES']
        size=128
        while max(d0.textlength(l,font=ImageFont.truetype(font,size)) for l in lines)>820: size-=2
        f=ImageFont.truetype(font,size); lh=int(size*1.12)
        cw,ch=960,lh*len(lines)+200
        mask=Image.new('L',(cw,ch),0); md=ImageDraw.Draw(mask)
        pts=[(x,18+rnd.uniform(-13,13)) for x in range(10,cw-9,26)]
        pts+=[(cw-18+rnd.uniform(-9,9),y) for y in range(40,ch-30,26)]
        pts+=[(x,ch-20+rnd.uniform(-13,13)) for x in range(cw-10,9,-26)]
        pts+=[(18+rnd.uniform(-9,9),y) for y in range(ch-40,30,-26)]
        md.polygon(pts,fill=255)
        tex=paper.resize((cw,ch))
        c=Image.new('RGBA',(cw,ch),(0,0,0,0)); c.paste(tex,(0,0),mask)
        d=ImageDraw.Draw(c); y=105
        for i,l in enumerate(lines):
            d.text((cw/2,y+lh/2),l,font=f,fill=VB if i==0 else (20,20,20),anchor='mm'); y+=lh
        s.card=c; s.under_y=y+18; s.cw=cw
        s.shadow=Image.new('RGBA',(cw+60,ch+60),(0,0,0,0)); s.shadow.paste((0,0,0,130),(30,40),mask); s.shadow=s.shadow.filter(ImageFilter.GaussianBlur(16))
        s.ic=icon(kind)
        s.leaves=[(leaf(230,(75,174,79)),-35,-70,-60),(leaf(170,VB),25,60,-130),(leaf(210,(139,195,74)),140,900,ch-120),(leaf(150,(75,174,79)),215,790,ch-60)]
        s.conf=[(rnd.uniform(0,2*math.pi),rnd.uniform(25,62),rnd.choice([AM,CEL,ROSA,(255,255,255),(139,195,74)]),rnd.uniform(14,28)) for _ in range(55)]
    def draw(s,frame,age,total):
        W,H=frame.size
        ease=lambda p:1-(1-p)**3
        def back(p): p-=1; return 1+2.7*p**3+1.7*p**2
        out=max(0,(age-(total-7))/7)
        p=min(1,(age+1)/10); z=max(0.05,back(p)); ang=-2.5+(1-ease(p))*14
        cy=560
        d=ImageDraw.Draw(frame)
        for a,v,col,r in s.conf:
            t=age-3
            if t<0 or t>30: continue
            x=W/2+math.cos(a)*v*t*0.85; y=cy+math.sin(a)*v*t*0.7+0.9*t*t
            rr=r*(1-t/34); q=a+t*0.4
            d.polygon([(x+rr*math.cos(q+k*2.09),y+rr*math.sin(q+k*2.09)) for k in range(3)],fill=col)
        L=Image.new('RGBA',(1160,s.card.height+420),(0,0,0,0)); ox,oy=100,200
        L.alpha_composite(s.shadow,(ox-30,oy-30))
        for im,a,lx,ly in s.leaves:
            g=ease(min(1,max(0,age-4)/10))
            if g<=0.05: continue
            li=im.resize((max(1,int(im.width*g)),)*2,Image.BILINEAR).rotate(a+5*math.sin(age/4),expand=True,resample=Image.BILINEAR)
            L.alpha_composite(li,(max(0,int(ox+lx+im.width/2-li.width/2)),max(0,int(oy+ly+im.height/2-li.height/2))))
        L.alpha_composite(s.card,(ox,oy))
        ld=ImageDraw.Draw(L)
        u=ease(min(1,max(0,age-9)/10))
        if u>0:   # subrayado a mano
            x0=ox+170; x1=x0+int(620*u)
            for k,(col,off,wd) in enumerate([((75,174,79),0,18),(AM,17,9)]):
                ld.line([(x,oy+s.under_y+off+7*math.sin((x-x0)/95+k)) for x in range(x0,x1+1,8)],fill=col,width=wd,joint='curve')
        q=min(1,max(0,age-5)/9)
        if q>0:
            iz=max(0.05,back(q)); ic=s.ic.resize((int(190*iz),)*2,Image.BILINEAR).rotate(8*math.sin(age/3),resample=Image.BILINEAR)
            L.alpha_composite(ic,(int(ox+s.cw/2-ic.width/2),int(oy+12-ic.height/2)))
        L=L.resize((max(1,int(L.width*z)),max(1,int(L.height*z))),Image.BILINEAR).rotate(ang,expand=True,resample=Image.BILINEAR)
        dx=int(-W*1.2*out**2)
        frame.paste(L,((W-L.width)//2+dx,cy-L.height//2),L)
        # destellos
        if 6<age<26:
            for sx,sy,ph in [(130,330,0),(950,380,4),(160,850,8),(930,830,2)]:
                r=34*abs(math.sin((age+ph)/3.2))
                d.polygon([(sx,sy-r),(sx+r*.25,sy-r*.25),(sx+r,sy),(sx+r*.25,sy+r*.25),(sx,sy+r),(sx-r*.25,sy+r*.25),(sx-r,sy),(sx-r*.25,sy-r*.25)],fill=(255,255,255))
def hud(frame,sec,prog,logo):
    d=ImageDraw.Draw(frame,'RGBA'); w=(1080-60-3*12)/4
    for i in range(4):
        x=30+i*(w+12); d.rounded_rectangle([x,34,x+w,46],6,fill=(255,255,255,90))
        f=1 if i<sec else (prog if i==sec else 0)
        if f>0.02: d.rounded_rectangle([x,34,x+w*f,46],6,fill=(75,174,79,255))
    frame.paste(logo,(1080-logo.width-28,70),logo)
