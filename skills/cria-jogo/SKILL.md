---
name: "cria-jogo"
description: "Cria jogos originais do zero, da ideia ao protótipo jogável, no navegador, Godot, Unity ou Unreal. Use quando pedirem para criar, planejar, melhorar ou testar um jogo ou combate."
---

# Cria jogo

Versão independente e modificada, em português, inspirada nos guias do OpenGame (github.com/nexu-io/opengame, licença Apache 2.0). Não precisa do OpenGame Studio, de conta nem de chave.

## 1. Escolha onde o jogo roda

Respeite a engine que a pessoa escolher. Se ela não escolheu:

- **Navegador (HTML, Canvas ou Three.js):** padrão para testar uma ideia. Joga na hora, até no celular.
- **Godot:** gratuita e leve, boa para 2D, 3D simples e projeto de uma pessoa.
- **Unity:** muitos assets e tutoriais, boa para celular e 3D médio. Confira a licença atual antes de falar de custo.
- **Unreal:** 3D realista. Pede PC forte e mais tempo.

Para Godot, Unity e Unreal, entregue scripts, cenas ou projeto e os passos para abrir. Diga claramente o que não foi testado na engine. Confira a versão instalada e a documentação dela antes de usar uma API que muda.

## 2. Feche a ideia em uma página

Pergunte só o que muda o jogo, no máximo três coisas por vez. Assuma o resto e avise.

- **Frase do jogo:** quem você é, o que faz e contra o quê.
- **Sensação:** o que o jogador sente o tempo todo.
- **Ciclo de 30 segundos:** ação, resposta, recompensa.
- **Diferencial:** uma regra que muda como se joga, não só o visual.
- **Momento de pico:** a cena que a pessoa vai contar para um amigo.
- **Fora desta versão:** o que não entra agora.

## 3. Construa nesta ordem

1. Personagem andando em um mapa simples.
2. Uma ação principal e um inimigo que reage.
3. Vitória, derrota e recomeço.
4. Ajuste até ficar gostoso de jogar.
5. Só então: progresso, itens, mais inimigos, chefe, arte e história.

Se o ciclo principal falhar duas vezes, proponha outra ação central em vez de mexer em número para sempre.

## 4. Faça o combate ter peso

Valores de partida, para ajustar jogando:

- **Golpe normal:** pausa de 45 a 70 ms em quem bate e em quem apanha, com clarão, som e recuo.
- **Golpe forte:** pausa de 80 a 120 ms, tremor maior e mais partículas.
- **Comando guardado:** o que for apertado durante a pausa sai logo depois. A esquiva interrompe o ataque comum.
- **Aviso do inimigo:** todo golpe perigoso tem sinal claro antes, em cor diferente da área de ataque do jogador.
- **Ajuda na mira:** o golpe puxa de leve para o alvo mais próximo na direção certa, sem passar dele.
- **Fôlego:** ao menos 0,4 s sem tomar dano depois de apanhar.
- **Em plataforma:** cerca de 100 ms de tolerância para pular na beirada e para o pulo apertado cedo.

Junte velocidade, dano, pausa, tremor e ritmo de inimigos em um único bloco de configuração.

## 5. Deixe legível

- Contraste em camadas: chão mais apagado, obstáculos no meio, herói e perigos em destaque.
- Objetivo e controles entendidos em três segundos.
- Teclado, controle e toque quando fizer sentido. Botão de toque com 48 px ou mais.
- Tecla solta quando a janela perde o foco, para o personagem não andar sozinho.
- Câmera suave, que não atravessa parede.
- Som para ação, dano e vitória, com opção de desligar.

## 6. Arte e som

- Protótipo pode usar formas simples. Não gaste geração de imagem antes de o jogo ficar bom.
- Use assets com licença que permita o uso, como CC0, e anote nome, origem e licença.
- Se houver conector de sprites ou modelos 3D, veja o saldo e peça autorização antes de gastar crédito.
- Mantenha um só estilo: mesma paleta, luz e proporção.
- Crie mundo, nomes, personagens, mapas e música próprios. Referência a outro jogo serve para gênero e sensação, não para copiar personagem, arte ou nome. Não extraia arquivos de jogos comerciais.

## 7. Teste antes de entregar

Rode o jogo quando houver como e confira:

- Começa, ganha, perde e recomeça sem travar.
- Ninguém atravessa parede nem sai do mapa.
- O começo não mata o jogador antes de ele entender.
- Texto e botões cabem no computador e no celular.
- O salvamento funciona, se existir.
- Nenhum erro no console.

Corrija o que quebra primeiro e o visual depois. Teste automático não diz se é divertido: peça para a pessoa jogar e contar onde foi chato, injusto ou confuso.

## 8. Entrega

Em poucas linhas: o que dá para jogar, os controles, o que foi testado, o que não foi e o próximo passo que mais melhora o jogo. Publique ou compartilhe só se a pessoa pedir.