#!/usr/bin/env python3
"""Luta em Código Aberto — motor de render v0.2
Desenha lutadores articulados quadro a quadro (Pillow) e monta MP4 com ffmpeg.
Sem janela de geração de vídeo."""
import math, os, subprocess, sys
from PIL import Image, ImageDraw

W, H, FPS = 720, 1280, 30
DUR = 10
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saida")
os.makedirs(OUT, exist_ok=True)

def lerp(a, b, t): return a + (b - a) * t
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): return t * t * (3 - 2 * t)

def lutador(d, x, y, s, cor, faixa, pose, t, virado=1):
    """Rig articulado simples: cabeça, tronco, braços e pernas com juntas."""
    # pose: dict com ângulos (graus) de braçoE, braçoD, pernaE, pernaD, inclinação
    cab = (x + pose.get('incl', 0) * s, y - 2.6 * s)
    pesc = (x + pose.get('incl', 0) * 0.7 * s, y - 2.25 * s)
    quadril = (x, y - 1.25 * s)
    def junta(origem, ang, comp):
        a = math.radians(ang)
        return (origem[0] + math.sin(a) * comp * virado, origem[1] + math.cos(a) * comp)
    cotE = junta(pesc, pose['bE'], 0.75 * s); maoE = junta(cotE, pose['bE'] + pose.get('cotE', -30), 0.7 * s)
    cotD = junta(pesc, pose['bD'], 0.75 * s); maoD = junta(cotD, pose['bD'] + pose.get('cotD', -30), 0.7 * s)
    joeE = junta(quadril, pose['pE'], 0.65 * s); peE = junta(joeE, pose['pE'] + pose.get('joeE', 15), 0.65 * s)
    joeD = junta(quadril, pose['pD'], 0.65 * s); peD = junta(joeD, pose['pD'] + pose.get('joeD', 15), 0.65 * s)
    larg = max(6, int(s * 0.16))
    for a, b in [(pesc, quadril), (pesc, cotE), (cotE, maoE), (pesc, cotD), (cotD, maoD),
                 (quadril, joeE), (joeE, peE), (quadril, joeD), (joeD, peD)]:
        d.line([a, b], fill=cor, width=larg)
        d.ellipse([b[0]-larg/2, b[1]-larg/2, b[0]+larg/2, b[1]+larg/2], fill=cor)
    r = 0.34 * s
    d.ellipse([cab[0]-r, cab[1]-r, cab[0]+r, cab[1]+r], outline=cor, width=larg)
    # faixa na cabeça (marca do personagem)
    d.line([(cab[0]-r, cab[1]-r*0.35), (cab[0]+r, cab[1]-r*0.35)], fill=faixa, width=max(5, int(s*0.14)))
    d.line([(cab[0]-r*virado, cab[1]-r*0.35), (cab[0]-r*virado-0.35*s*virado, cab[1]+0.1*s+math.sin(t*9)*6)], fill=faixa, width=max(4, int(s*0.1)))
    return cab

def fundo(d, t, cenario):
    if cenario == 0:  # cidade destruída, céu de fim de tarde
        for i in range(H):
            f = i / H
            d.line([(0, i), (W, i)], fill=(int(lerp(38, 120, f)), int(lerp(30, 70, f)), int(lerp(70, 60, f))))
        d.ellipse([W*0.68, 90, W*0.68+110, 200], fill=(255, 170, 80))
        for bx, bw, bh in [(0,150,520),(120,110,380),(470,130,460),(580,140,340)]:
            d.rectangle([bx, H-300-bh, bx+bw, H-300], fill=(35, 32, 45))
            for wy in range(H-300-bh+30, H-340, 60):
                for wx in range(bx+15, bx+bw-20, 38):
                    if (wx*7+wy) % 3: d.rectangle([wx, wy, wx+18, wy+26], fill=(255, 205, 110))
        d.rectangle([0, H-300, W, H], fill=(52, 44, 48))
    else:  # vulcão
        for i in range(H):
            f = i / H
            d.line([(0, i), (W, i)], fill=(int(lerp(60, 140, f)), int(lerp(18, 40, f)), int(lerp(30, 25, f))))
        d.polygon([(60, H-300), (W//2, 300), (W-60, H-300)], fill=(70, 38, 34))
        d.polygon([(W//2-55, 385), (W//2, 300), (W//2+55, 385)], fill=(255, 90, 30))
        for k in range(5):
            x0 = W//2 + (k-2)*38
            d.line([(x0, 390), (x0+(k-2)*55, H-320)], fill=(255, 120, 40), width=7)
        d.rectangle([0, H-300, W, H], fill=(45, 26, 24))
        for k in range(26):  # brasas subindo
            bx = (k*97 + int(t*60)) % W; by = H - ((k*173 + int(t*130)) % 700)
            d.ellipse([bx, by, bx+5, by+5], fill=(255, 160, 60))

def pose_em(t, quem):
    """Coreografia da luta de exemplo (10s)."""
    if quem == 'heroi':
        if t < 2:  # corre pra cima
            f = t/2; passo = math.sin(t*14)*38
            return lerp(90, 250, ease(f)), {'bE':-40+passo,'bD':40-passo,'pE':35+passo,'pD':-35-passo,'incl':0.25}
        if t < 4:  # troca de socos
            g = math.sin((t-2)*math.pi*3)
            return 250 + g*14, {'bE':-95 if g>0 else -30,'bD':-30 if g>0 else -95,'cotE':0,'cotD':0,'pE':28,'pD':-28,'incl':0.15}
        if t < 6:  # carrega poder
            treme = math.sin(t*40)*4
            return 240+treme, {'bE':-55,'bD':-55,'cotE':55,'cotD':55,'pE':40,'pD':-40,'incl':-0.1}
        if t < 7:  # rajada
            return 235, {'bE':-92,'bD':-88,'cotE':0,'cotD':0,'pE':45,'pD':-20,'incl':-0.2}
        if t < 8.5:  # voa atrás (teleporte aéreo)
            f = (t-7)/1.5
            return lerp(235, 470, ease(f)), {'bE':-150,'bD':60,'pE':70,'pD':-50,'incl':0.4}
        # fatality: soco de energia
        f = clamp((t-8.5)/0.7)
        return lerp(470, 430, ease(f)), {'bE':-30,'bD':-95,'cotD':0,'pE':35,'pD':-45,'incl':0.3}
    else:  # robô
        if t < 2: return 560, {'bE':-25,'bD':25,'pE':22,'pD':-22,'incl':-0.05}
        if t < 4:  # bloqueia
            g = math.sin((t-2)*math.pi*3)
            return 545 + abs(g)*8, {'bE':-80,'bD':-70,'cotE':70,'cotD':80,'pE':30,'pD':-30,'incl':-0.15}
        if t < 6: return 550, {'bE':-40,'bD':-40,'cotE':40,'cotD':40,'pE':35,'pD':-35,'incl':-0.1}
        if t < 7:  # atingido pela rajada, voa pra trás (muda cenário)
            f = (t-6)
            return lerp(550, 640, ease(f)), {'bE':-140,'bD':-120,'pE':60,'pD':-70,'incl':-0.7}
        if t < 8.5:  # levanta no vulcão
            f = (t-7)/1.5
            return 600, {'bE':lerp(-120,-45,ease(f)),'bD':lerp(-100,-35,ease(f)),'pE':30,'pD':-30,'incl':lerp(-0.6,-0.1,ease(f))}
        f = clamp((t-8.5)/0.7)  # cai no fatality
        return lerp(600, 660, ease(f)), {'bE':-150,'bD':-130,'pE':80,'pD':-80,'incl':lerp(-0.1,-1.1,ease(f))}

def quadro(t):
    img = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(img, 'RGBA')
    cenario = 0 if t < 6.4 else 1
    # shake de câmera nos impactos
    shake = 0
    for impacto in (6.0, 6.4, 9.2):
        if abs(t-impacto) < 0.18: shake = int((0.18-abs(t-impacto))*90)
    dx = int(math.sin(t*90)*shake); dy = int(math.cos(t*80)*shake//2)
    base = Image.new('RGB', (W, H)); bd = ImageDraw.Draw(base, 'RGBA')
    fundo(bd, t, cenario)
    img.paste(base, (dx, dy)); d = ImageDraw.Draw(img, 'RGBA')
    chao = H - 300
    hx, hp = pose_em(t, 'heroi'); rx, rp = pose_em(t, 'robo')
    hy = chao + 130 - (170*math.sin(clamp((t-7)/1.5)*math.pi) if 7 <= t < 8.5 else 0)
    ry = chao + 150 - (120*math.sin(clamp(t-6)*math.pi) if 6 <= t < 7 else 0)
    # aura carregando poder
    if 4 <= t < 6:
        r = 90 + (t-4)*55 + math.sin(t*22)*10
        d.ellipse([hx-r, hy-190-r, hx+r, hy-190+r], outline=(90, 200, 255, 200), width=6)
        d.ellipse([hx-42, hy-232, hx+42, hy-148], fill=(160, 225, 255, 220))
    lutador(d, rx, ry, 105, (70, 72, 85), (255, 60, 60), rp, t, virado=-1)
    lutador(d, hx, hy, 88, (18, 18, 24), (40, 130, 255), hp, t, virado=1)
    # rajada de energia
    if 6 <= t < 7:
        f = clamp((t-6)/0.25)
        x2 = lerp(hx+80, rx-60, f)
        for larg, cor in [(46,(70,170,255,110)),(26,(140,215,255,190)),(12,(255,255,255,255))]:
            d.line([(hx+70, hy-205), (x2, ry-235)], fill=cor, width=larg)
        d.ellipse([x2-55, ry-290, x2+55, ry-180], fill=(255, 240, 200, 230))
    # impacto do fatality: tela racha
    if t >= 9.2:
        f = clamp((t-9.2)/0.3)
        cx, cy = rx-40, ry-230
        for ang in range(0, 360, 32):
            a = math.radians(ang)
            d.line([(cx, cy), (cx+math.cos(a)*330*f, cy+math.sin(a)*330*f)], fill=(255,255,255,220), width=3)
        d.ellipse([cx-70*f, cy-70*f, cx+70*f, cy+70*f], fill=(255,255,240,235))
    return img

def main():
    frames = os.path.join(OUT, "frames"); os.makedirs(frames, exist_ok=True)
    total = DUR * FPS
    for i in range(total):
        quadro(i / FPS).save(os.path.join(frames, f"f{i:04d}.png"))
        if i % 60 == 0: print(f"{i}/{total}", flush=True)
    mp4 = os.path.join(OUT, "luta-exemplo.mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", mp4],
                   check=True, capture_output=True)
    # folha de contato para auditoria
    folha = Image.new('RGB', (W//2*5, H//2*2), (20,20,20))
    for k in range(10):
        im = quadro(k + 0.5).resize((W//2, H//2))
        folha.paste(im, ((k % 5)*W//2, (k//5)*H//2))
    folha.save(os.path.join(OUT, "folha-contato.jpg"), quality=88)
    print("OK", mp4)

if __name__ == "__main__":
    main()
