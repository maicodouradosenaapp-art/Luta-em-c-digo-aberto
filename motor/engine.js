// Luta em Código Aberto — motor v0.1 (esqueleto)
// Transforma uma cena descrita em JSON em quadros desenhados em canvas.
// Render final: quadros -> ffmpeg -> MP4. Sem janela de geração de vídeo.

const FPS_PADRAO = 30;
const LARGURA = 1080;
const ALTURA = 1920;

// Um lutador é um rig articulado: cabeça, tronco, braços e pernas com IK simples.
function criarLutador(personagem) {
  return {
    nome: personagem.nome,
    cor: personagem.cor || '#111111',
    marca: personagem.marca || null, // ex.: faixa, chapéu, capa
    poderes: personagem.poderes || [],
    fatality: personagem.fatality || null,
    x: 0, y: 0, viradoPara: 1,
    pose: 'parado',
  };
}

// Ações de coreografia que o motor sabe executar (cresce a cada versão):
const ACOES = [
  'parado', 'correr', 'soco', 'chute', 'bloqueio', 'esquiva',
  'mortal', 'queda', 'levantar', 'teleporte', 'voar',
  'carregar-poder', 'rajada-energia', 'fatality',
];

// Câmera cinematográfica:
const CAMERA = ['plano-aberto', 'zoom-impacto', 'slow-motion', 'travelling', 'angulo-heroi', 'close-rosto'];

function validarCena(cena) {
  const erros = [];
  if (!cena.duracaoSegundos) erros.push('cena sem duração');
  for (const trecho of cena.trechos || []) {
    for (const acao of Object.values(trecho.acoes || {})) {
      if (!ACOES.includes(acao)) erros.push('ação desconhecida: ' + acao);
    }
    if (trecho.camera && !CAMERA.includes(trecho.camera)) erros.push('câmera desconhecida: ' + trecho.camera);
  }
  return erros;
}

module.exports = { criarLutador, validarCena, ACOES, CAMERA, FPS_PADRAO, LARGURA, ALTURA };
