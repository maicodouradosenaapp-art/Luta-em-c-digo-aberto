# Skill — Luta em Código Aberto

## O que faz
A pessoa dá um comando simples (ex.: "luta do meu herói contra um titã, 30 segundos") e a skill entrega um **MP4 pronto**, criado 100% em código, sem gastar janela de geração de vídeo.

## Quem cria os personagens é a pessoa
Este repositório **não traz elenco pronto**. Quem baixa cria os **próprios personagens, do seu jeito**: nome, visual, poderes, estilo de luta e fatality. A skill só faz tudo funcionar da maneira que agrada a pessoa — ela pergunta o que falta, registra as escolhas e mantém os personagens **fixos** dali em diante (mesmo visual e poderes em todo vídeo, evoluindo só na história).

## Fluxo
1. **Comando** — tema, personagens, duração, estilo
2. **Personagens da pessoa** — criados por ela na primeira vez e salvos em `personagens/`; nos próximos vídeos, a skill já conhece o elenco
3. **Roteiro** — a skill escreve a luta em cenas com evolução da história (começo, virada, clímax, final)
4. **Coreografia avançada** — sequências estilo Dragon Ball Z: trocas rápidas, teleporte, rajadas, perseguição aérea, impacto com câmera tremendo
5. **Câmera cinematográfica** — zoom de impacto, slow motion, travelling, ângulo baixo de herói, close no rosto antes do golpe final
6. **Efeitos e poderes** — aura, energia carregando, explosão, raios, poeira, faíscas, tela rachando
7. **Mudança de cenário no meio da luta** — estilo Mortal Kombat: o golpe joga o lutador para outro cenário (parede quebra, cai em outro lugar, luta continua)
8. **Fatality** — finalização especial do vencedor, com pausa dramática e câmera lenta
9. **Render** — MP4 vertical 9:16 (1080×1920) ou 16:9, com som
10. **Auditoria** — conferência quadro a quadro antes de entregar (sem personagem duplicado, sem cabeça solta, contador certo)

## Regras
- A pessoa manda no visual e no estilo; a skill se adapta, não impõe elenco nem tema
- Personagem criado fica fixo: não muda de visual entre vídeos sem a pessoa pedir
- Toda luta tem evolução: não é só troca de golpe, tem história
- Qualidade acima de quantidade: cena confusa não entrega
- Zero janela de vídeo: tudo em código
