#!/usr/bin/env python3
"""Luta em Código Aberto — motor v1.0 — comando completo: troca de cenário, fatality, evolução
Meta de qualidade: fundo vazio, lutadores grandes e coloridos, corpo com peso,
pausa dramática, objeto da cena como arma, zoom de escala. MP4 via ffmpeg."""
import math, os, subprocess, wave, struct
from PIL import Image, ImageDraw

W, H, FPS, DUR = 720, 1280, 30, 12
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saida")
os.makedirs(OUT, exist_ok=True)

def lerp(a,b,t): return a+(b-a)*t
def clamp(v,a=0.,b=1.): return max(a,min(b,v))
def ease(t): t=clamp(t); return t*t*(3-2*t)
def seg(t,a,b): return clamp((t-a)/(b-a))

def lutador(d,x,y,s,cor,pose,virado=1,esticar=1.0):
    """Rig grande, traço grosso, squash & stretch."""
    sy=s*esticar; sx=s/math.sqrt(esticar)
    cab=(x+pose.get('incl',0)*sx, y-2.55*sy)
    pesc=(x+pose.get('incl',0)*0.7*sx, y-2.18*sy)
    quad=(x, y-1.18*sy)
    def junta(o,ang,comp):
        a=math.radians(ang); return (o[0]+math.sin(a)*comp*virado, o[1]+math.cos(a)*comp)
    cotE=junta(pesc,pose['bE'],0.72*s); maoE=junta(cotE,pose['bE']+pose.get('cotE',-35),0.68*s)
    cotD=junta(pesc,pose['bD'],0.72*s); maoD=junta(cotD,pose['bD']+pose.get('cotD',-35),0.68*s)
    joeE=junta(quad,pose['pE'],0.62*s); peE=junta(joeE,pose['pE']+pose.get('joeE',18),0.62*s)
    joeD=junta(quad,pose['pD'],0.62*s); peD=junta(joeD,pose['pD']+pose.get('joeD',18),0.62*s)
    larg=max(10,int(s*0.20))
    for a,b in [(pesc,quad),(pesc,cotE),(cotE,maoE),(pesc,cotD),(cotD,maoD),
                (quad,joeE),(joeE,peE),(quad,joeD),(joeD,peD)]:
        d.line([a,b],fill=cor,width=larg)
        d.ellipse([b[0]-larg/2,b[1]-larg/2,b[0]+larg/2,b[1]+larg/2],fill=cor)
    r=0.36*s
    d.ellipse([cab[0]-r,cab[1]-r*esticar,cab[0]+r,cab[1]+r*esticar],outline=cor,width=larg)
    return cab, maoD

CHAO=1010
def estado(t):
    """Retorna (laranja, azul, circulo) — x, y, escala, pose, esticar."""
    # 0-2: laranja entra, olha o círculo; azul entra do outro lado
    if t<2:
        f=ease(seg(t,0,1.6)); passo=math.sin(t*11)*30 if t<1.6 else 0
        L=(lerp(-80,215,f),CHAO,150,{'bE':-25+passo,'bD':25-passo,'pE':30+passo,'pD':-30-passo,'incl':0.08},1.0)
        f2=ease(seg(t,0.7,2)); passo2=math.sin(t*11)*30 if t<2 else 0
        A=(lerp(800,505,f2),CHAO,150,{'bE':-25+passo2,'bD':25-passo2,'pE':30+passo2,'pD':-30-passo2,'incl':-0.08},1.0)
        C=(360,CHAO-95,95,0)
    # 2-3: pausa dramática — encaram, agacham devagar
    elif t<3:
        f=ease(seg(t,2,3)); ag=lerp(1.0,0.82,f)
        L=(215,CHAO,150,{'bE':-55,'bD':-35,'cotE':50,'cotD':60,'pE':42,'pD':-42,'incl':0.18},ag)
        A=(505,CHAO,150,{'bE':-55,'bD':-35,'cotE':50,'cotD':60,'pE':42,'pD':-42,'incl':-0.18},ag)
        C=(360,CHAO-95,95,0)
    # 3-5.5: explosão — trocas rápidas no ar e no chão
    elif t<5.5:
        g=math.sin((t-3)*math.pi*2.6); salto=abs(math.sin((t-3)*math.pi*1.3))*150
        L=(300+g*55,CHAO-salto,150,{'bE':-100 if g>0 else -35,'bD':-35 if g>0 else -100,'cotE':5,'cotD':5,'pE':65,'pD':-55,'incl':0.3},1.12)
        A=(430-g*40,CHAO-salto*0.7,150,{'bE':-85,'bD':-75,'cotE':65,'cotD':75,'pE':55,'pD':-60,'incl':-0.3},1.05)
        C=(360,CHAO-95,95,0)
    # 5.5-7: azul voa pra trás, cai, laranja pega o círculo
    elif t<7:
        f=ease(seg(t,5.5,6.2)); f2=ease(seg(t,6.2,7))
        L=(lerp(300,265,f2),CHAO,150,{'bE':-40,'bD':lerp(-40,-105,f2),'cotD':10,'pE':38,'pD':-38,'incl':0.22},lerp(1.0,0.9,f2))
        A=(lerp(430,610,f),CHAO-140*math.sin(seg(t,5.5,6.4)*math.pi),150,
           {'bE':-150,'bD':-125,'pE':75,'pD':-80,'incl':lerp(-0.3,-0.9,f)},1.0)
        C=(lerp(360,360,f2),lerp(CHAO-95,CHAO-330,f2),95,0)
    # 7-8.5: laranja gira o círculo sobre a cabeça (carregando), azul levanta
    elif t<8.5:
        giro=(t-7)*math.pi*4
        L=(265,CHAO,150,{'bE':-165,'bD':-150,'cotE':15,'cotD':15,'pE':45,'pD':-45,'incl':0.05},1.06)
        f=ease(seg(t,7,8.2))
        A=(600,CHAO,150,{'bE':lerp(-140,-60,f),'bD':lerp(-120,-40,f),'pE':40,'pD':-40,'incl':lerp(-0.8,-0.15,f)},lerp(0.85,1.0,f))
        C=(265+math.cos(giro)*40,CHAO-430+math.sin(giro)*26,95,giro)
    # 8.5-9.3: arremessa o círculo
    elif t<9.3:
        f=ease(seg(t,8.5,9.3))
        L=(300,CHAO,150,{'bE':-60,'bD':-95,'cotD':0,'pE':48,'pD':-30,'incl':0.35},1.08)
        A=(600,CHAO,150,{'bE':-80,'bD':-70,'cotE':60,'cotD':70,'pE':42,'pD':-42,'incl':-0.2},0.9)
        C=(lerp(265,565,f),lerp(CHAO-430,CHAO-300,f)-math.sin(f*math.pi)*60,95,f*9)
    # 9.3-10.5: impacto — azul cai, círculo quica; pausa
    elif t<10.5:
        f=ease(seg(t,9.3,10.0))
        L=(300,CHAO,150,{'bE':-30,'bD':-45,'cotD':40,'pE':35,'pD':-35,'incl':0.12},1.0)
        A=(lerp(600,655,f),CHAO,150,{'bE':-155,'bD':-135,'pE':85,'pD':-85,'incl':lerp(-0.2,-1.15,f)},0.92)
        C=(lerp(565,470,f),CHAO-95-abs(math.sin(seg(t,9.3,10.5)*math.pi*2))*70*(1-f*0.5),95,9+f*4)
    # 10.5-12: laranja sobe no círculo e posa vencedor (zoom de escala)
    else:
        f=ease(seg(t,10.5,11.3))
        L=(lerp(300,400,f),lerp(CHAO,CHAO-185,f),150,{'bE':-160,'bD':-25,'cotD':25,'pE':22,'pD':-22,'incl':0.05},1.05)
        A=(655,CHAO,150,{'bE':-155,'bD':-135,'pE':85,'pD':-85,'incl':-1.15},0.92)
        C=(lerp(470,400,f),CHAO-95,95,13)
    return L,A,C

def quadro(t):
    fundo=(8,8,12)
    if t>=9.3:
        f=clamp((t-9.3)/1.2); fundo=(int(8+52*f),int(8+10*f),int(12-4*f))
    img=Image.new('RGB',(W,H),fundo); d=ImageDraw.Draw(img,'RGBA')
    if t>=9.3:  # brilho de lava no horizonte
        f=clamp((t-9.3)/1.2)
        for k in range(26):
            yy=CHAO+10-k*7
            d.line([(0,yy),(W,yy)],fill=(255,90,30,int(120*f*(1-k/26))),width=7)
    # zoom de câmera: aproxima na pausa e no final
    zoom=1.0+0.16*math.sin(seg(t,2,3)*math.pi)+0.22*ease(seg(t,10.5,12))+0.55*math.sin(seg(t,8.5,9.6)*math.pi)
    shake=0
    for imp in (3.0,5.5,9.3):
        if abs(t-imp)<0.16: shake=int((0.16-abs(t-imp))*110)
    dx=int(math.sin(t*95)*shake); dy=int(math.cos(t*85)*shake//2)
    # chão: uma linha só
    d.line([(30,CHAO+6),(W-30,CHAO+6)],fill=(90,90,105),width=5)
    L,A,C=estado(t)
    # círculo (objeto da cena)
    cx,cy,cr,rot=C
    d.ellipse([cx-cr,cy-cr,cx+cr,cy+cr],outline=(240,240,245),width=11)
    px=cx+math.cos(rot)*cr; py=cy+math.sin(rot)*cr
    d.ellipse([px-13,py-13,px+13,py+13],fill=(240,240,245))
    # sombras
    for (x,y,s,pose,est) in (L,A):
        alt=clamp(1-(CHAO-y)/420,0.25,1)
        d.ellipse([x-95*alt,CHAO-8,x+95*alt,CHAO+16],fill=(0,0,0,120))
    lutador(d,A[0],A[1],A[2],(45,140,255),A[3],virado=-1,esticar=A[4])
    lutador(d,L[0],L[1],L[2],(255,125,20),L[3],virado=1,esticar=L[4])
    # linhas de velocidade na explosão
    if 3<=t<5.5:
        for k in range(9):
            y=430+k*62+int(math.sin(t*30+k)*8); x=(k*173+int(t*900))% (W+260)-130
            d.line([(x,y),(x+110,y)],fill=(255,255,255,90),width=4)
    # impacto do círculo
    if 9.3<=t<9.9:
        f=seg(t,9.3,9.9)
        for ang in range(0,360,36):
            a=math.radians(ang)
            d.line([(565,CHAO-300),(565+math.cos(a)*250*f,CHAO-300+math.sin(a)*250*f)],fill=(255,255,255,215),width=4)




    # FATALITY: letras caem com peso no final
    if t>=10.6:
        from PIL import ImageFont
        try: fonte=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",76)
        except Exception: fonte=ImageFont.load_default()
        palavra="FATALITY"; larg_total=470; x0=(W-larg_total)//2
        for i,letra in enumerate(palavra):
            dt=t-10.6-i*0.09
            if dt<0: continue
            queda=min(1,dt/0.32); yy=int(-120+ (300+120)*(queda*queda))
            if queda>=1: yy=300-int(abs(math.sin((dt-0.32)*9))*22*max(0,1-(dt-0.32)*2))
            d.text((x0+i*59,yy),letra,font=fonte,fill=(255,60,40),stroke_width=3,stroke_fill=(60,0,0))
    # aura de energia ao carregar o círculo (7-8.5) e rastro no arremesso
    import random as _r2
    if 7<=t<8.5:
        f=seg(t,7,8.5); rnd=_r2.Random(int(t*30))
        for k in range(46):
            ang=rnd.uniform(0,6.28); raio=rnd.uniform(90,215)*(0.55+0.45*f)
            px=L[0]+math.cos(ang)*raio; py=CHAO-215+math.sin(ang)*raio*1.25-(t-7)*55
            r=rnd.uniform(3,9)
            d.ellipse([px-r,py-r,px+r,py+r],fill=(255,170,60,200))
        # faíscas elétricas em volta do círculo
        for k in range(7):
            ang=rnd.uniform(0,6.28); x0,y0=C[0],C[1]
            x1=x0+math.cos(ang)*130; y1=y0+math.sin(ang)*130
            xm=(x0+x1)/2+rnd.uniform(-26,26); ym=(y0+y1)/2+rnd.uniform(-26,26)
            d.line([(x0,y0),(xm,ym),(x1,y1)],fill=(255,225,150),width=3)
    if 8.5<=t<9.3:
        for atraso in range(1,7):
            tt=t-atraso*0.035
            if tt>=8.5:
                _,_,C2=estado(tt); rr=C2[2]*(1-atraso*0.09)
                d.ellipse([C2[0]-rr,C2[1]-rr,C2[0]+rr,C2[1]+rr],outline=(255,190,90,max(0,150-atraso*24)),width=6)
    # objetos com física: pilha de caixas que o azul destrói ao cair (6.4s)
    import random as _r
    caixas=[(618,CHAO-62),(618,CHAO-186),(618,CHAO-310)]
    if t<6.4:
        for (bx,by) in caixas:
            d.rectangle([bx-60,by-60,bx+60,by+60],outline=(200,170,120),width=7)
            d.line([(bx-60,by-60),(bx+60,by+60)],fill=(200,170,120),width=4)
            d.line([(bx+60,by-60),(bx-60,by+60)],fill=(200,170,120),width=4)
    else:
        dt=t-6.4; rnd=_r.Random(42)
        for i,(bx,by) in enumerate(caixas):
            for k in range(7):
                ang=rnd.uniform(-2.6,-0.4); vel=rnd.uniform(140,420)
                px=bx+math.cos(ang)*vel*dt+120*dt; py=by+math.sin(ang)*vel*dt+640*dt*dt
                if py>CHAO-8: py=CHAO-8-abs(math.sin(dt*7+k))*26*max(0,1-dt)
                tam=rnd.uniform(9,22); rot=dt*rnd.uniform(3,9)+k
                pts=[(px+math.cos(rot+j*2.1)*tam,py+math.sin(rot+j*2.1)*tam) for j in range(3)]
                d.polygon(pts,outline=(200,170,120),width=4)
    # quique do círculo com perda de energia (depois do impacto)
    # (o círculo já quica na coreografia; aqui entra a sombra que acompanha)
    # partículas: poeira nos pousos e faíscas nos impactos (simuladas)
    import random
    for (t0,cx0,cor_p,n_p,forca) in [(3.0,360,(200,200,210),26,240),(5.5,470,(255,210,140),34,320),(6.4,610,(200,190,180),30,260),(9.3,565,(255,230,170),44,420)]:
        dt=t-t0
        if 0<=dt<0.9:
            rnd=random.Random(int(t0*100))
            for k in range(n_p):
                ang=rnd.uniform(-math.pi,0); vel=rnd.uniform(0.4,1.0)*forca
                px=cx0+math.cos(ang)*vel*dt; py=CHAO-40+math.sin(ang)*vel*dt+520*dt*dt
                if py<CHAO+4:
                    r=max(2,int(7*(1-dt/0.9)))
                    d.ellipse([px-r,py-r,px+r,py+r],fill=cor_p+(int(220*(1-dt/0.9)),))
    # rachadura no chão onde o azul cai
    if t>=6.4:
        f=clamp((t-6.4)/0.4)
        for k,ang in enumerate((-170,-145,-20,-5,160,15)):
            a=math.radians(ang); comp=(90+k*22)*f
            d.line([(610,CHAO+6),(610+math.cos(a)*comp,CHAO+6+abs(math.sin(a))*comp*0.35)],fill=(150,150,165),width=3)
    # smear: fantasmas do braço nos golpes rápidos
    if 3<=t<5.5:
        for atraso,alfa in [(0.045,90),(0.09,45)]:
            L2,A2,C2=estado(max(0,t-atraso))
            lutador(d,L2[0],L2[1],L2[2],(255,125,20,alfa),L2[3],virado=1,esticar=L2[4])
    if zoom!=1.0 or shake:
        nw,nh=int(W*zoom),int(H*zoom)
        # câmera segue o círculo durante o arremesso
        foco_x=0
        if 8.5<=t<9.6:
            foco_x=int((C[0]-W//2)*0.55*math.sin(seg(t,8.5,9.6)*math.pi))
        img=img.resize((nw,nh),Image.LANCZOS).crop(((nw-W)//2+dx+foco_x,(nh-H)//2+dy,(nw-W)//2+dx+foco_x+W,(nh-H)//2+dy+H))
    # giro de câmera no impacto final
    if 9.3<=t<10.2:
        ang=math.sin(seg(t,9.3,10.2)*math.pi)*4.5
        img=img.rotate(ang,resample=Image.BILINEAR,fillcolor=(8,8,12))
    return img

def som():
    sr=22050; dur=DUR; n=sr*dur
    dados=[0.0]*n
    def impacto(t0,freq,vol,dec=0.22):
        for i in range(int(sr*dec)):
            idx=int(t0*sr)+i
            if idx<n:
                env=math.exp(-i/(sr*dec)*4)
                dados[idx]+=vol*env*math.sin(2*math.pi*freq*i/sr)*(1-i/(sr*dec)*0.5)
    for t0 in (3.0,3.38,3.77,4.15,4.54,4.92,5.3): impacto(t0,140,0.5,0.13)
    impacto(5.5,90,0.9,0.35); impacto(8.5,500,0.25,0.3); impacto(9.3,70,1.0,0.5)
    impacto(11.3,660,0.3,0.4); impacto(11.55,880,0.3,0.5)
    caminho=os.path.join(OUT,"som.wav")
    with wave.open(caminho,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*30000)) for v in dados))
    return caminho

def main():
    frames=os.path.join(OUT,"frames10"); os.makedirs(frames,exist_ok=True)
    total=DUR*FPS
    for i in range(total):
        quadro(i/FPS).save(os.path.join(frames,f"f{i:04d}.png"))
        if i%90==0: print(f"{i}/{total}",flush=True)
    mp4=os.path.join(OUT,"luta-v10.mp4")
    subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",os.path.join(frames,"f%04d.png"),
                    "-i",som(),"-c:v","libx264","-pix_fmt","yuv420p","-crf","19",
                    "-c:a","aac","-shortest",mp4],check=True,capture_output=True)
    folha=Image.new('RGB',(W//2*6,H//2*2),(15,15,15))
    for k in range(12):
        folha.paste(quadro(k+0.5).resize((W//2,H//2)),((k%6)*W//2,(k//6)*H//2))
    folha.save(os.path.join(OUT,"folha-v10.jpg"),quality=88)
    print("OK",mp4)

if __name__=="__main__":
    main()
