// Cena NOSSA (Luta em Código Aberto) sobre o motor base stick-figure-film (MIT).
// Comando de exemplo: "luta de 15s, cenário troca no meio, termina com fatality"
import { createScene } from '../engine/scene.js';
import { flight } from '../engine/moves.js';
import { drawGround, scribble, cube, protractor, setSquare, DEFAULT_PAGE } from '../engine/kit.js';

const S = createScene({ id: 'nossa', title: 'Luta em Código Aberto — cena 1', duration: 15, score: 'duel' });

S.fighters({
  A: [
    { t: 0, p: 'stand', x: 560, face: 1 },
    { t: 0.6, p: 'run1', x: 700, e: 'lin' },
    { t: 1.1, p: 'run2', x: 830, e: 'lin' },
    { t: 1.5, p: 'aStance', x: 880 },
    { t: 2.2, p: 'crouch', x: 880, e: 'in' },
    { t: 2.5, p: 'thrust', x: 950, e: 'out' },
    { t: 3.1, p: 'aStance', x: 920 },
    { t: 3.8, p: 'hitBack', x: 860 },
    { t: 4.5, p: 'stagger', x: 830 },
    { t: 5.2, p: 'crouch', x: 840, e: 'in' },
    ...flight(5.2, 6.0, [840, 0], [1010, 0], 4200, [[5.6, { p: 'airUp' }]], { p: 'landDeep' }),
    { t: 6.6, p: 'aStance', x: 1020 },
    { t: 7.5, p: 'guard1', x: 1000 },
    { t: 8.6, p: 'windBack', x: 990, e: 'in' },
    { t: 9.0, p: 'slashEnd', x: 1060, e: 'out' },
    { t: 9.8, p: 'aStance', x: 1040 },
    { t: 11.0, p: 'crouch', x: 1040, e: 'in' },
    ...flight(11.0, 12.0, [1040, 0], [1230, 0], 4600, [[11.5, { p: 'airUp' }]], { p: 'threePoint' }),
    { t: 12.8, p: 'stand', x: 1240 },
    { t: 15, p: 'aStance', x: 1240 },
  ],
  B: [
    { t: 0, p: 'stand', x: 1320, face: -1 },
    { t: 0.7, p: 'bRun1', x: 1200, e: 'lin' },
    { t: 1.2, p: 'bRun2', x: 1080, e: 'lin' },
    { t: 1.5, p: 'bStance', x: 1040 },
    { t: 2.5, p: 'fold', x: 1080 },
    { t: 3.2, p: 'bStance', x: 1060 },
    { t: 3.7, p: 'thrust', x: 960, e: 'out' },
    { t: 4.4, p: 'bStance', x: 990 },
    { t: 5.6, p: 'hitBack', x: 1060 },
    { t: 6.4, p: 'stagger', x: 1090 },
    { t: 7.5, p: 'bStance', x: 1100 },
    { t: 9.0, p: 'flyBack', x: 1220 },
    { t: 9.7, p: 'landDeep', x: 1260 },
    { t: 10.6, p: 'kneel', x: 1260 },
    { t: 11.8, p: 'hitBack', x: 1320 },
    { t: 12.6, p: 'lying', x: 1360 },
    { t: 15, p: 'lying', x: 1360 },
  ],
});


S.weapon('regua', [
  { t: 0, type: 'ruler', at: [760, 10], ang: 0 },
  { t: 1.5, by: 'A', ang: 65 },
  { t: 2.2, by: 'A', ang: 40 },
  { t: 2.5, by: 'A', ang: 105, e: 'out' },
  { t: 3.8, by: 'A', ang: 60 },
  { t: 5.2, by: 'A', ang: 80 },
  { t: 8.6, by: 'A', ang: 150, e: 'in' },
  { t: 9.0, by: 'A', ang: -40, e: 'out' },
  { t: 11.0, by: 'A', ang: 120 },
  { t: 12.0, by: 'A', ang: -20, e: 'out' },
  { t: 15, by: 'A', ang: 55 },
]);
S.weapon('lapis', [
  { t: 0, type: 'pencil', at: [1180, 10], ang: 0 },
  { t: 1.5, by: 'B', ang: -65 },
  { t: 3.7, by: 'B', ang: -110, e: 'out' },
  { t: 5.6, by: 'B', ang: -60 },
  { t: 9.0, by: 'B', ang: -30 },
  { t: 11.8, by: 'B', ang: -90 },
  { t: 12.6, type: 'pencil', at: [1420, 10], ang: 12 },
  { t: 15, type: 'pencil', at: [1420, 10], ang: 12 },
]);

S.camera([
  { t: 0, x: 940, y: -200, z: 1.25 },
  { t: 2.0, a: 1, y: -170, z: 2.7, e: 'io' },
  { t: 6.0, a: 1, y: -160, z: 2.1, e: 'io' },
  { t: 9.0, a: 1, y: -150, z: 2.4, e: 'io' },
  { t: 12.0, a: 1, y: -150, z: 2.7, e: 'io' },
  { t: 15, a: 1, x: 30, y: -140, z: 3.0, r: 2, e: 'io' },
]);

S.step({ t: 0.6, x: 700, weight: 0.4 });
S.step({ t: 1.1, x: 830, weight: 0.4 });
S.whoosh({ t: 2.35, x: 920, size: 'm' });
S.hit({ t: 2.5, x: 1010, h: 130, size: 1, weight: 0.8 });
S.whoosh({ t: 3.55, x: 960, size: 'm' });
S.hit({ t: 3.7, x: 900, h: 130, size: 1, weight: 0.8 });
S.whoosh({ t: 5.2, x: 840, size: 's' });
S.hit({ t: 5.9, x: 1040, h: 120, size: 1.1, weight: 0.9 });
S.land({ t: 6.0, x: 1010, weight: 0.5 });
S.whoosh({ t: 8.8, x: 1030, size: 'l' });
S.hit({ t: 9.0, x: 1120, h: 140, size: 1.3, weight: 1, impact: true, ring: true });
S.land({ t: 9.7, x: 1260, weight: 0.8 });
S.whoosh({ t: 11.0, x: 1040, size: 'm' });
S.hit({ t: 11.9, x: 1280, h: 110, size: 1.4, weight: 1, impact: true, shock: true });
S.land({ t: 12.0, x: 1230, weight: 0.7 });
S.land({ t: 12.6, x: 1360, weight: 0.9 });

S.env({
  far(ctx, t) {
    // troca de cenário no meio: o rabisco muda aos 7.5s
    scribble(ctx, t < 7.5 ? 'round 1' : 'FINAL', 900, -520, 72, -0.03);
    scribble(ctx, 'x² + y² = r²', 620, -430, 44, 0.02);
    scribble(ctx, 'sen²θ + cos²θ = 1', 1180, -440, 40, -0.02);
    cube(ctx, 560, -330, 80, 7, 1.6);
    protractor(ctx, 1330, -300, 120, 1.6, 5);
    setSquare(ctx, [[430, 0], [610, 0], [430, -240]], [[478, -40], [545, -40], [478, -155]], 9, 1.6);
  },
  stage(ctx, t, { vb, px }) {
    drawGround(ctx, DEFAULT_PAGE.x0 + 8, DEFAULT_PAGE.x1 - 8, vb, px);
  },
  surface: () => 0,
});

export default S.build();
