---
name: animacao-de-game
description: Cria vídeos curtos com cara de videogame, em 3D feito por código - mundo aberto estilo PS2 com MISSÃO CUMPRIDA, simulador de vida, bonecos de blocos, mundo de cubos que se constrói sozinho e 3D antigo pixelado. Use quando pedirem animação ou vídeo em estilo de game, jogo antigo, PS1, PS2, blocos, voxel ou "minha vida como um jogo".
---

# Animação de game

Cinco estilos do claude-animation-skills (github.com/artemnovitckii/claude-animation-skills), Copyright (c) 2026 Artem Novitckii, licença MIT. Esta versão troca o renderizador original por um local: não baixa nada, não pede chave e não envia dados. Os vídeos saem em mp4 vertical, 1080x1920, 30 quadros por segundo e **sem som**.

`$SKILL` é a pasta deste arquivo.

## Escolha o estilo

| Pasta | O que é | Cena pronta | Duração |
|---|---|---|---|
| `ps2` | Mundo aberto de 2004: radar, estrelas de procurado, título dourado | Vovó foge da polícia fazendo drift | 4,4 s |
| `sims` | Simulador de vida: casa cortada, cristal, barras de necessidade | Rapaz faz torrada e pega fogo | 4,4 s |
| `roblox` | Bonecos de blocos, coloridos, com legenda de uma palavra | O chão da escola vira lava | 4,4 s |
| `minecraft` | Mundo de cubos | Casinha que se constrói bloco por bloco | 4 s |
| `low-poly` | 3D de PS1, com pixel grande e canto tremido | Cachorro esperando na estação | 4,8 s |

Leia `estilos/<pasta>/GUIA.md` antes de usar o estilo. Ele tem os campos, os limites de texto e as peças para montar outra cena.

## Dois caminhos

**Só trocar o texto e as cores.** É rápido. Escreva um spec e rode:

```bash
python3 "$SKILL/estilos/ps2/build.py" meu-video.json --snap 1.0,2.6,3.6   # confira os quadros primeiro
python3 "$SKILL/estilos/ps2/build.py" meu-video.json                       # vídeo final e folha de conferência
```

Exemplo de `meu-video.json`: `{"title": "MISSÃO CUMPRIDA", "sub": "chegou pra ceia", "prompt": "Aperte ✕ pro drift", "plate": "PKZ"}`

**Contar outra história.** Copie o `template.html` do estilo para o lado do spec, coloque `"template": "minha-cena.html"` no spec, mantenha a parte STYLE KIT e reescreva a parte SCENE. O `GUIA.md` lista as peças em `ps2`, `sims` e `roblox`. Avise que leva algumas rodadas, e mostre quadros parados antes do vídeo final.

## Regras

- Precisa de Python 3 com Playwright, Chrome ou Chromium, e ffmpeg. Se faltar algum, diga qual.
- O spec e os arquivos gerados ficam na pasta de trabalho, nunca dentro da skill.
- Tudo na cena depende só do tempo `t`. Nada de relógio nem sorteio dentro de `renderAt`.
- Rode com `--snap` e olhe os quadros antes do vídeo final: texto inteiro, dentro da moldura e com os acentos certos. `board` no `roblox` e `sign`, `prev` e `next` no `low-poly` não aceitam acento.
- O vídeo final leva de um a alguns minutos. Avise antes.
- Para som, junte uma faixa com ffmpeg, ou use os efeitos de outra skill de vídeo. Você não consegue ouvir, então peça para a pessoa conferir.
- Use personagens, nomes, lojas e mapas originais. Não coloque logotipo, personagem, música nem arte de um jogo real. Os nomes das pastas descrevem o estilo; não há vínculo com as empresas.
- Ninguém se machuca: o que voa é fruta, caixa e calota.

## Entrega

Mande o mp4, diga em uma linha o que mudou na cena e o que não foi verificado. Ofereça no máximo um próximo passo.
