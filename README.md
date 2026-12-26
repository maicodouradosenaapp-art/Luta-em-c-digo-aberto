# Luta em Código Aberto 🥊

Para criarmos vídeos de luta em código — animação de luta rápida renderizada 100% em código, sem gastar janela de geração de vídeo.

## A ideia

- Personagens articulados (rig com IK) desenhados em código
- Movimentos de luta: soco, chute, esquiva, mortal, queda, levantar
- Câmera cinematográfica: zoom de impacto, shake, slow motion
- Render em MP4 vertical 9:16 para Shorts/Reels/TikTok
- Custo zero por vídeo: só código + ffmpeg

## Estado

Em construção. Motor de referência em teste: stick-figure-film (JavaScript + canvas + ffmpeg, MIT) — luta em tinta sobre página de caderno.

## Como vai funcionar

1. Descrevemos a luta em cenas (quem ataca, quem defende, qual golpe)
2. O código anima quadro a quadro
3. Auditoria automática confere erros (personagem duplicado, cabeça solta, contador)
4. Sai o MP4 pronto para postar
