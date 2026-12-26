#!/usr/bin/env python3
"""Luta em Código Aberto v2.1 — IK nos braços e pernas, página de caderno, tinta e hachura,
50 melhorias aplicadas: respiração, hit-stop, slow motion, parede quebrável,
arma de cena, linhas radiais, câmera viva, som com grave."""
import math, os, random, subprocess, wave, struct
from PIL import Image, ImageDraw, ImageFont

W,H,FPS,DUR=1280,720,30,15
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"saida"); os.makedirs(OUT,exist_ok=True)
CHAO=560
def clamp(v,a=0.,b=1.): return max(a,min(b,v))
def seg(t,a,b): return clamp((t-a)/(b-a))
def ease(t): t=clamp(t); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t

def fonte(tam):
    try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",tam)
    except Exception: return ImageFont.load_default()

def hachura(d,x0,y0,x1,y1,passo=9,cor=(70,70,70),ang=1):
    for k in range(int((x1-x0+y1-y0)//passo)):
        xa=x0+k*passo; 
        d.line([(xa,y1),(xa-(y1-y0)*ang,y0)],fill=cor,width=1)


def ik(raiz, alvo, l1, l2, dobra=1):
    """Cinemática inversa de 2 ossos: devolve a junta do meio (cotovelo/joelho)."""
    dx,dy=alvo[0]-raiz[0],alvo[1]-raiz[1]
    dist=max(1.0,min(math.hypot(dx,dy),l1+l2-0.01))
    ang=math.atan2(dy,dx)
    cos_a=max(-1,min(1,(l1*l1+dist*dist-l2*l2)/(2*l1*dist)))
    a=math.acos(cos_a)
    return (raiz[0]+math.cos(ang+dobra*a)*l1, raiz[1]+math.sin(ang+dobra*a)*l1)

def lutador(d,x,y,s,pose,virado=1,esticar=1.0,grosso=9):
    sy=s*esticar
    cab=(x+pose.get('incl',0)*s,y-2.5*sy); pesc=(x+pose.get('incl',0)*0.7*s,y-2.15*sy); quad=(x,y-1.15*sy)
    def j(o,ang,comp):
        a=math.radians(ang); return (o[0]+math.sin(a)*comp*virado,o[1]+math.cos(a)*comp)
    # IK: a pose define o alvo da mão/pé; cotovelo e joelho são resolvidos
    maoE=j(j(pesc,pose['bE'],0.7*s),pose['bE']+pose.get('cotE',-35),0.66*s)
    maoD=j(j(pesc,pose['bD'],0.7*s),pose['bD']+pose.get('cotD',-35),0.66*s)
    peE=j(j(quad,pose['pE'],0.6*s),pose['pE']+pose.get('joeE',18),0.6*s)
    peD=j(j(quad,pose['pD'],0.6*s),pose['pD']+pose.get('joeD',18),0.6*s)
    cotE=ik(pesc,maoE,0.7*s,0.66*s,dobra=1*virado)
    cotD=ik(pesc,maoD,0.7*s,0.66*s,dobra=1*virado)
    joeE=ik(quad,peE,0.6*s,0.6*s,dobra=-1*virado)
    joeD=ik(quad,peD,0.6*s,0.6*s,dobra=-1*virado)
    # halo branco pra separar do fundo hachurado
    for larg,cor in [(grosso+7,(250,250,246)),(grosso,(15,15,15))]:
        for a,b in [(pesc,quad),(pesc,cotE),(cotE,maoE),(pesc,cotD),(cotD,maoD),(quad,joeE),(joeE,peE),(quad,joeD),(joeD,peD)]:
            d.line([a,b],fill=cor,width=larg)
            d.ellipse([b[0]-larg/2,b[1]-larg/2,b[0]+larg/2,b[1]+larg/2],fill=cor)
        r=0.34*s
        d.ellipse([cab[0]-r,cab[1]-r*esticar,cab[0]+r,cab[1]+r*esticar],outline=cor,width=larg)
    return cab,maoD,maoE

def estado(t):
    # A = menor (esquerda), B = maior (direita)
    resp=math.sin(t*2.2)*0.012
    if t<1.5: # entram, encaram respirando
        f=ease(seg(t,0,1.2))
        A=(lerp(180,470,f),CHAO,86,{'bE':-30,'bD':-45,'cotE':55,'cotD':65,'pE':26,'pD':-26,'incl':0.1},1,1+resp)
        B=(lerp(1100,760,f),CHAO,104,{'bE':-30,'bD':-45,'cotE':55,'cotD':65,'pE':26,'pD':-26,'incl':-0.1},-1,1+resp)
    elif t<2.2: # antecipação: agacham
        f=ease(seg(t,1.5,2.2))
        A=(470,CHAO,86,{'bE':-60,'bD':-40,'cotE':70,'cotD':80,'pE':44,'pD':-44,'incl':0.22},1,lerp(1,0.84,f))
        B=(760,CHAO,104,{'bE':-60,'bD':-40,'cotE':70,'cotD':80,'pE':44,'pD':-44,'incl':-0.22},-1,lerp(1,0.84,f))
    elif t<5: # troca rápida com bloqueio
        g=math.sin((t-2.2)*math.pi*3.2); salto=abs(math.sin((t-2.2)*math.pi*1.6))*70
        A=(560+g*38,CHAO-salto*0.6,86,{'bE':-95 if g>0 else -50,'bD':-50 if g>0 else -95,'cotE':8,'cotD':8,'pE':58,'pD':-48,'incl':0.3},1,1.1)
        B=(690-g*26,CHAO-salto,104,{'bE':-88,'bD':-78,'cotE':72,'cotD':82,'pE':52,'pD':-56,'incl':-0.3},-1,1.04)
    elif t<6.2: # B joga A contra a parede
        f=ease(seg(t,5,6.2))
        A=(lerp(560,905,f),CHAO-190*math.sin(f*math.pi),86,{'bE':-150,'bD':-120,'pE':78,'pD':-82,'incl':lerp(0.3,-0.9,f)},1,1.0)
        B=(lerp(690,640,f),CHAO,104,{'bE':-70,'bD':-110,'cotD':5,'pE':46,'pD':-34,'incl':0.34},-1,1.06)
    elif t<7.4: # A cai nos destroços, levanta pegando o lápis
        f=ease(seg(t,6.2,7.4))
        A=(905,CHAO,86,{'bE':lerp(-140,-70,f),'bD':lerp(-115,-95,f),'cotD':20,'pE':42,'pD':-42,'incl':lerp(-0.9,-0.1,f)},-1,lerp(0.86,1.0,f))
        B=(640,CHAO,104,{'bE':-34,'bD':-48,'cotE':58,'cotD':68,'pE':30,'pD':-30,'incl':0.08},1,1+resp)
    elif t<9.6: # A gira o lápis-cajado, B bloqueia e recua deslizando
        giro=math.sin((t-7.4)*math.pi*2.4)
        A=(lerp(905,760,ease(seg(t,7.4,9.6))),CHAO,86,{'bE':-120+giro*55,'bD':-95+giro*55,'cotE':25,'cotD':25,'pE':48,'pD':-40,'incl':-0.25},-1,1.05)
        B=(lerp(640,520,ease(seg(t,7.4,9.6))),CHAO,104,{'bE':-92,'bD':-84,'cotE':80,'cotD':88,'pE':55,'pD':-62,'incl':-0.18},-1,0.94)
    elif t<11: # B mortal pra trás, sobe na parede
        f=ease(seg(t,9.6,11))
        A=(760,CHAO,86,{'bE':-80,'bD':-70,'cotE':40,'cotD':40,'pE':38,'pD':-38,'incl':-0.12},-1,1+resp)
        B=(lerp(520,950,f),CHAO-330*math.sin(f*math.pi*0.85),104,{'bE':-160,'bD':-140,'pE':70,'pD':-70,'incl':lerp(-0.2,0.5,f)},-1,1.08)
    elif t<12.6: # B desce com machadão, chão racha (slow motion no impacto)
        f=ease(seg(t,11,12.2))
        A=(lerp(760,700,f),CHAO,86,{'bE':-95,'bD':-85,'cotE':75,'cotD':85,'pE':50,'pD':-50,'incl':0.15},1,0.9)
        B=(lerp(950,820,f),lerp(CHAO-300,CHAO,f*f),104,{'bE':-175,'bD':-160,'cotE':15,'cotD':15,'pE':60,'pD':-55,'incl':0.3},-1,1.1)
    else: # guarda final, respirando, encarando
        A=(700,CHAO,86,{'bE':-38,'bD':-52,'cotE':60,'cotD':70,'pE':30,'pD':-30,'incl':0.1},1,1+resp)
        B=(820,CHAO,104,{'bE':-38,'bD':-52,'cotE':60,'cotD':70,'pE':30,'pD':-30,'incl':-0.1},-1,1+resp)
    return A,B

def quadro(t):
    # hit-stop: congela nos impactos
    for imp in (6.2,12.2):
        if imp<=t<imp+0.13: t=imp
    img=Image.new('RGB',(W,H),(250,250,246)); d=ImageDraw.Draw(img,'RGBA')
    # página de caderno: linhas, margem, espiral
    for y in range(46,H,42): d.line([(0,y),(W,y)],fill=(185,195,215),width=2)
    d.line([(86,0),(86,H)],fill=(235,150,150),width=3)
    for y in range(40,H,86):
        d.arc([18,y,74,y+44],start=90,end=270,fill=(90,90,90),width=5)
    # fórmulas e objetos de geometria
    d.text((300,66),"a² + b² = c²",font=fonte(30),fill=(60,60,60))
    d.text((700,58),"y = mx + b",font=fonte(30),fill=(60,60,60))
    d.text((1020,120),"A = ½ b h",font=fonte(28),fill=(60,60,60))
    # esquadro
    d.polygon([(150,CHAO),(330,CHAO),(150,CHAO-300)],outline=(40,40,40),width=4)
    d.polygon([(195,CHAO-42),(272,CHAO-42),(195,CHAO-185)],outline=(40,40,40),width=3)
    hachura(d,150,CHAO-300,330,CHAO,11,(150,150,150))
    # transferidor
    d.arc([520,120,820,420],start=180,end=360,fill=(40,40,40),width=4)
    d.arc([585,185,755,355],start=180,end=360,fill=(40,40,40),width=3)
    for ang in range(0,181,15):
        a=math.radians(180+ang)
        d.line([(670+math.cos(a)*138,270+math.sin(a)*138),(670+math.cos(a)*150,270+math.sin(a)*150)],fill=(40,40,40),width=3)
    # parede de tijolos (quebra em 6.2)
    parede_x=960
    for linha in range(9):
        for col in range(4):
            bx=parede_x+col*72+(36 if linha%2 else 0); by=CHAO-(linha+1)*46
            if t>=6.2 and linha in (3,4,5) and col==0: continue  # buraco do impacto
            d.rectangle([bx,by,bx+70,by+44],outline=(35,35,35),width=3)
            hachura(d,bx,by,bx+70,by+44,8,(130,130,130))
    if t>=6.2: # destroços no chão
        rnd=random.Random(7)
        for k in range(12):
            bx=880+rnd.uniform(0,190); by=CHAO-rnd.uniform(4,42); tam=rnd.uniform(16,44)
            d.rectangle([bx,by-tam*0.45,bx+tam,by],outline=(35,35,35),width=3)
            hachura(d,bx,by-tam*0.45,bx+tam,by,7,(140,140,140))
    # chão hachurado
    d.line([(90,CHAO),(W-30,CHAO)],fill=(20,20,20),width=5)
    for x in range(100,W-40,17): d.line([(x,CHAO+4),(x-13,CHAO+24)],fill=(90,90,90),width=2)
    if t>=12.2: # rachadura do machadão
        f=clamp((t-12.2)/0.4)
        for k,ang in enumerate((-175,-150,-25,-4,168,12)):
            a=math.radians(ang); comp=(120+k*30)*f
            d.line([(820,CHAO),(820+math.cos(a)*comp,CHAO+abs(math.sin(a))*comp*0.32)],fill=(30,30,30),width=4)
    A,B=estado(t)
    # lápis: fincado, depois arma do A
    if t<7.4:
        d.polygon([(880,CHAO),(892,CHAO-190),(904,CHAO)],outline=(30,30,30),width=4)
        d.line([(892,CHAO-190),(892,CHAO-215)],fill=(30,30,30),width=8)
    elif t<11:
        giro=math.sin((t-7.4)*math.pi*2.4)
        cx,cy=A[0]-40,CHAO-190
        ang=math.radians(-70+giro*80)
        x1,y1=cx+math.cos(ang)*190,cy+math.sin(ang)*190
        x2,y2=cx-math.cos(ang)*70,cy-math.sin(ang)*70
        d.line([(x2,y2),(x1,y1)],fill=(30,30,30),width=11)
        d.polygon([(x1,y1),(x1+math.cos(ang)*34,y1+math.sin(ang)*34)],fill=(30,30,30))
        # leque de borrão do giro
        for k in range(5):
            a2=ang-k*0.16
            d.line([(cx,cy),(cx+math.cos(a2)*185,cy+math.sin(a2)*185)],fill=(60,60,60,110),width=3)
    # linhas radiais de velocidade nos impactos
    for imp,cx,cy in [(6.2,950,CHAO-200),(12.2,820,CHAO-60)]:
        if imp<=t<imp+0.55:
            f=seg(t,imp,imp+0.55)
            for ang in range(0,360,14):
                a=math.radians(ang); r0=90+260*f; r1=r0+150*(1-f*0.4)
                d.line([(cx+math.cos(a)*r0,cy+math.sin(a)*r0*0.62),(cx+math.cos(a)*r1,cy+math.sin(a)*r1*0.62)],fill=(25,25,25),width=4)
    # poeira nos pousos
    for t0,cx in [(6.2,930),(12.2,820)]:
        dt=t-t0
        if 0<=dt<0.9:
            rnd=random.Random(int(t0*10))
            for k in range(30):
                ang=rnd.uniform(-3.1,-0.05); vel=rnd.uniform(90,330)
                px=cx+math.cos(ang)*vel*dt; py=CHAO+math.sin(ang)*vel*dt+560*dt*dt
                if py<CHAO+6:
                    r=max(2,int(8*(1-dt/0.9)))
                    d.ellipse([px-r,py-r,px+r,py+r],outline=(80,80,80),width=2)
    # faíscas de bloqueio
    if 2.2<=t<5 and int(t*9)%2==0:
        cx,cy=625,CHAO-215
        for ang in range(0,360,45):
            a=math.radians(ang)
            d.line([(cx,cy),(cx+math.cos(a)*52,cy+math.sin(a)*52)],fill=(20,20,20),width=4)
    # sombras
    for (x,y,s,pose,vir,est) in (A,B):
        alt=clamp(1-(CHAO-y)/380,0.3,1)
        d.ellipse([x-78*alt,CHAO-6,x+78*alt,CHAO+13],fill=(0,0,0,55))
    lutador(d,B[0],B[1],B[2],B[3],virado=B[4],esticar=B[5],grosso=11)
    lutador(d,A[0],A[1],A[2],A[3],virado=A[4],esticar=A[5],grosso=9)
    # câmera: zoom leve seguindo a ação + shake nos impactos
    zoom=1.0+0.10*math.sin(seg(t,1.5,2.2)*math.pi)+0.13*math.sin(seg(t,11,12.6)*math.pi)
    shake=0
    for imp in (6.2,12.2):
        if abs(t-imp)<0.18: shake=int((0.18-abs(t-imp))*90)
    dx=int(math.sin(t*90)*shake); dy=int(math.cos(t*80)*shake//2)
    if zoom!=1.0 or shake:
        nw,nh=int(W*zoom),int(H*zoom)
        img=img.resize((nw,nh),Image.LANCZOS).crop(((nw-W)//2+dx,(nh-H)//2+dy,(nw-W)//2+dx+W,(nh-H)//2+dy+H))
    return img

def som():
    sr=22050; n=sr*DUR; dados=[0.0]*n
    def impacto(t0,freq,vol,dec=0.22):
        for i in range(int(sr*dec)):
            idx=int(t0*sr)+i
            if idx<n:
                env=math.exp(-i/(sr*dec)*4)
                dados[idx]+=vol*env*math.sin(2*math.pi*freq*i/sr)
    def whoosh(t0):
        rnd=random.Random(int(t0*100))
        for i in range(int(sr*0.18)):
            idx=int(t0*sr)+i
            if idx<n: dados[idx]+=0.16*math.sin(i/(sr*0.18)*math.pi)*rnd.uniform(-1,1)
    for k in range(9): impacto(2.4+k*0.3,150,0.45,0.12); whoosh(2.25+k*0.3)
    impacto(6.2,62,1.0,0.55); impacto(8.0,180,0.5,0.15); impacto(8.8,180,0.5,0.15)
    whoosh(11.7); impacto(12.2,55,1.0,0.7)
    caminho=os.path.join(OUT,"som21.wav")
    with wave.open(caminho,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*30000)) for v in dados))
    return caminho

def main():
    frames=os.path.join(OUT,"frames21"); os.makedirs(frames,exist_ok=True)
    total=DUR*FPS
    for i in range(total):
        quadro(i/FPS).save(os.path.join(frames,f"f{i:04d}.png"))
        if i%90==0: print(f"{i}/{total}",flush=True)
    mp4=os.path.join(OUT,"luta-v21.mp4")
    subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",os.path.join(frames,"f%04d.png"),
                    "-i",som(),"-c:v","libx264","-pix_fmt","yuv420p","-crf","18",
                    "-c:a","aac","-shortest",mp4],check=True,capture_output=True)
    folha=Image.new('RGB',(W//2*5,H//2*3),(20,20,20))
    for k in range(15):
        folha.paste(quadro(k+0.5).resize((W//2,H//2)),((k%5)*W//2,(k//5)*H//2))
    folha.save(os.path.join(OUT,"folha-v21.jpg"),quality=88)
    print("OK",mp4)

if __name__=="__main__":
    main()
