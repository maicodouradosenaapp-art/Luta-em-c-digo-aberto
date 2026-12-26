# Técnicas estudadas — stick-figure-film (MIT)

Estudo do código de `lauroguedes/stick-figure-film-skill` (licença MIT, crédito ao autor)
para trazer as técnicas ao nosso motor, reescritas na nossa linguagem.

## O que o motor deles tem que o nosso ainda não tem

1. **IK de verdade** (`rig.js`): mão e pé são alvos no espaço; cotovelo e joelho
   são resolvidos por cinemática inversa. O nosso usa ângulos fixos por pose.
2. **Trilhas de keyframes** (`buildTrack`/`sample`): poses-chave interpoladas com
   easing por trecho, incluindo interpolação polar para giros.
3. **Voo balístico** (`flight`): salto com gravidade, pontos intermediários e pouso.
4. **Smear desenhado da pose** (`drawSmear`): borrão gerado amostrando a pose em
   tempos vizinhos, não fantasmas do corpo inteiro.
5. **Tinta com aspereza** (`ink.js`): linha com jitter de mão, hachura por polígono,
   rachaduras geradas por semente, halo branco para separar do fundo.
6. **FX por evento** (`fx.js`): poeira, explosão, anel de choque, respingo, destroços,
   faíscas — cada golpe é um evento com tempo, posição e força.
7. **Câmera por keyframes** (`camera.js`): enquadramento que segue os dois lutadores,
   shakes por evento, parallax.
8. **Armas como objetos** (`weapons.js`): 12 tipos, com estado próprio (na mão,
   voando, fincada), colocadas na mão do lutador.
9. **Som por cue sheet**: cada golpe gera imagem, som e shake no mesmo quadro.
10. **Auditoria**: folha de contato e lint de cena antes do render final.

## Plano de incorporação (reescrevendo, com crédito MIT)
- v2.1: IK nos braços e pernas do nosso rig
- v2.2: trilhas de keyframes com easing por trecho
- v2.3: FX por evento (um golpe = um evento completo)
- v2.4: tinta com aspereza e hachura por polígono
- v2.5: armas como objetos com estado
