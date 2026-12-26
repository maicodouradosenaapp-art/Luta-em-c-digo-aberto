// Cena NOSSA (Luta em Código Aberto) sobre o motor base stick-figure-film (MIT).
// Comando de exemplo: "luta de 15s, cenário troca no meio, termina com fatality"
import { createScene } from '../engine/scene.js';
import { flight } from '../engine/moves.js';
import { drawGround, scribble, cube, protractor, setSquare, makeBrickWall, DEFAULT_PAGE } from '../engine/kit.js';

const wall = makeBrickWall({ x0: 1340, x1: 1700, rows: 9, row: 46, bw: 108, seed: 77 });
wall.smash(4.9, 1380, -170, 150, { dir: 1 });
wall.crack(4.9, 1380, -170, [[0.6, -1], [1, -0.2], [0.4, 0.8]]);

const S = createScene({ id: 'nossa', title: 'Luta em Código Aberto — cena 1', duration: 9, score: 'duel' });

S.fighters({
  A: [
    { t: 0, p: 'run1', x: 640, face: 1 },
    { t: 0.35, p: 'run2', x: 790, e: 'lin' },
    { t: 0.6, p: 'aStance', x: 860 },
    { t: 1.0, p: 'thrust', x: 940, e: 'out' },
    { t: 1.35, p: 'aStance', x: 900 },
    { t: 1.7, p: 'slashEnd', x: 960, e: 'out' },
    { t: 2.05, p: 'hitBack', x: 870 },
    { t: 2.4, p: 'crouch', x: 880, e: 'in' },
    ...flight(2.4, 3.0, [880, 0], [1020, 0], 4200, [[2.7, { p: 'airUp' }]], { p: 'landDeep' }),
    { t: 3.4, p: 'thrust', x: 1080, e: 'out' },
    { t: 3.8, p: 'slashEnd', x: 1100, e: 'out' },
    { t: 4.2, p: 'guard1', x: 1040 },
    { t: 4.6, p: 'windBack', x: 1030, e: 'in' },
    { t: 4.9, p: 'slashEnd', x: 1120, e: 'out' },
    { t: 5.4, p: 'aStance', x: 1080 },
    { t: 5.9, p: 'crouch', x: 1080, e: 'in' },
    ...flight(5.9, 6.7, [1080, 0], [1260, 0], 4600, [[6.3, { p: 'airUp' }]], { p: 'threePoint' }),
    { t: 7.4, p: 'stand', x: 1270 },
    { t: 8.5, p: 'aStance', x: 1270 },
    { t: 9, p: 'aStance', x: 1270 },
  ],
  B: [
    { t: 0, p: 'bRun1', x: 1260, face: -1 },
    { t: 0.35, p: 'bRun2', x: 1110, e: 'lin' },
    { t: 0.6, p: 'bStance', x: 1030 },
    { t: 1.0, p: 'fold', x: 1070 },
    { t: 1.35, p: 'bStance', x: 1050 },
    { t: 1.7, p: 'hitBack', x: 1100 },
    { t: 2.0, p: 'thrust', x: 980, e: 'out' },
    { t: 2.5, p: 'bStance', x: 1020 },
    { t: 2.95, p: 'hitBack', x: 1090 },
    { t: 3.4, p: 'fold', x: 1130 },
    { t: 3.8, p: 'stagger', x: 1160 },
    { t: 4.3, p: 'bStance', x: 1140 },
    { t: 4.9, p: 'flyBack', x: 1260 },
    { t: 5.5, p: 'landDeep', x: 1290 },
    { t: 6.1, p: 'kneel', x: 1290 },
    { t: 6.6, p: 'hitBack', x: 1350 },
    { t: 7.3, p: 'lying', x: 1380 },
    { t: 9, p: 'lying', x: 1380 },
  ],
});


S.weapon('regua', [
  { t: 0, type: 'ruler', at: [760, 10], ang: 0 },
  { t: 0.6, by: 'A', ang: 65 },
  { t: 1.0, by: 'A', ang: 105, e: 'out' },
  { t: 1.7, by: 'A', ang: -30, e: 'out' },
  { t: 2.4, by: 'A', ang: 80 },
  { t: 3.4, by: 'A', ang: 105, e: 'out' },
  { t: 3.8, by: 'A', ang: -30, e: 'out' },
  { t: 4.6, by: 'A', ang: 150, e: 'in' },
  { t: 4.9, by: 'A', ang: -40, e: 'out' },
  { t: 5.9, by: 'A', ang: 120 },
  { t: 6.7, by: 'A', ang: -20, e: 'out' },
  { t: 9, by: 'A', ang: 55 },
]);
S.weapon('lapis', [
  { t: 0, type: 'pencil', at: [1180, 10], ang: 0 },
  { t: 0.6, by: 'B', ang: -65 },
  { t: 2.0, by: 'B', ang: -110, e: 'out' },
  { t: 2.95, by: 'B', ang: -60 },
  { t: 4.9, by: 'B', ang: -30 },
  { t: 6.6, by: 'B', ang: -90 },
  { t: 7.3, type: 'pencil', at: [1440, 10], ang: 12 },
  { t: 9, type: 'pencil', at: [1440, 10], ang: 12 },
]);

S.camera([
  { t: 0, x: 940, y: -200, z: 1.25 },
  { t: 2.0, a: 1, y: -170, z: 2.7, e: 'io' },
  { t: 6.0, a: 1, y: -160, z: 2.1, e: 'io' },
  { t: 9.0, a: 1, y: -150, z: 2.4, e: 'io' },
  { t: 12.0, a: 1, y: -150, z: 2.7, e: 'io' },
  { t: 15, a: 1, x: 30, y: -140, z: 3.0, r: 2, e: 'io' },
]);

S.whoosh({ t: 0.9, x: 900, size: 'm' });
S.hit({ t: 1.0, x: 1000, h: 130, size: 1, weight: 0.8 });
S.whoosh({ t: 1.6, x: 920, size: 'm' });
S.hit({ t: 1.7, x: 1040, h: 140, size: 1, weight: 0.8 });
S.whoosh({ t: 1.9, x: 980, size: 'm' });
S.hit({ t: 2.0, x: 920, h: 130, size: 1, weight: 0.8 });
S.whoosh({ t: 2.4, x: 880, size: 's' });
S.hit({ t: 2.95, x: 1050, h: 120, size: 1.1, weight: 0.9 });
S.land({ t: 3.0, x: 1020, weight: 0.5 });
S.hit({ t: 3.4, x: 1110, h: 130, size: 1, weight: 0.8 });
S.hit({ t: 3.8, x: 1130, h: 140, size: 1, weight: 0.8 });
S.whoosh({ t: 4.75, x: 1070, size: 'l' });
S.hit({ t: 4.9, x: 1160, h: 140, size: 1.3, weight: 1, impact: true, ring: true });
S.land({ t: 5.5, x: 1290, weight: 0.8 });
S.slowmo(4.75, 5.15, (st) => st.B.hip);
S.whoosh({ t: 5.9, x: 1080, size: 'm' });
S.hit({ t: 6.6, x: 1310, h: 110, size: 1.4, weight: 1, impact: true, shock: true });
S.land({ t: 6.7, x: 1260, weight: 0.7 });
S.land({ t: 7.3, x: 1380, weight: 0.9 });

S.env({
  far(ctx, t) {
    // troca de cenário no meio: o rabisco muda aos 7.5s
    scribble(ctx, t < 4.5 ? 'round 1' : 'FINAL', 900, -520, 72, -0.03);
    scribble(ctx, 'x² + y² = r²', 620, -430, 44, 0.02);
    scribble(ctx, 'sen²θ + cos²θ = 1', 1180, -440, 40, -0.02);
    cube(ctx, 560, -330, 80, 7, 1.6);
    protractor(ctx, 1330, -300, 120, 1.6, 5);
    setSquare(ctx, [[430, 0], [610, 0], [430, -240]], [[478, -40], [545, -40], [478, -155]], 9, 1.6);
  },
  stage(ctx, t, { vb, px }) {
    drawGround(ctx, DEFAULT_PAGE.x0 + 8, DEFAULT_PAGE.x1 - 8, vb, px);
    wall.draw(ctx, t);
    wall.drawDebris(ctx, t, true);
  },
  surface: () => 0,
});

export default S.build();
