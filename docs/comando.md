# Modelo de comando

A pessoa pede a luta em linguagem simples. A skill entende e completa o que faltar perguntando só o essencial.

## Exemplo de comando

> Faz uma luta de 30 segundos do meu herói de faixa azul contra um robô gigante, começa numa cidade destruída, no meio ele joga o robô pra dentro de um vulcão, com fatality no final.

## O que a skill extrai do comando

| Campo | Exemplo | Se faltar |
|---|---|---|
| duração | 30 segundos | padrão 30s |
| lutadores | herói de faixa azul × robô gigante | pergunta quem luta |
| cenário inicial | cidade destruída | escolhe um que combine |
| mudança de cenário | vulcão no meio da luta | sem mudança |
| poderes | (do arquivo do personagem) | usa os salvos |
| fatality | sim | pergunta sim/não |
| formato | vertical 9:16 | padrão 9:16 |
| estilo | épico / engraçado / sombrio | padrão épico |

## Depois do comando
1. Skill escreve o roteiro em cenas (`cenas/`) e mostra para aprovação rápida
2. Renderiza o MP4 em código
3. Audita quadro a quadro
4. Entrega o vídeo + o roteiro usado
