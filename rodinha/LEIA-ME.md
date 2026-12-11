# Rodinha Radical

Corrida de cadeira de rodas numa pista inflável em cima da água, com armas de brincadeira. Tem salas online por link e tela dividida no mesmo teclado. Começou como uma cópia do Feijão a Jato: aproveita o lobby, as salas, o placar, os mapas sorteados, as armadilhas e o macaco 3D.

## Rodar

Precisa do Node.js 18 ou mais novo.

```
cd rodinha
npm install
node server.js
```

Abra http://localhost:3001. Ele liga em `0.0.0.0`, então quem estiver na mesma rede entra por `http://SEU-IP:3001`. A porta muda com a variável `PORT`.

No Render: crie outro Web Service com Root Directory `rodinha`, Build Command `npm install` e Start Command `node server.js`.

## Controles

| | Jogador 1 | Jogador 2 | Controle |
|---|---|---|---|
| Virar | A / D | F / H | analógico ou direcional |
| Empurrar | W | T | A ou RT |
| Pular | E | Y | Y ou LB |
| Usar arma | S | G | B ou X |

## Direção

- Empurrar acelera aos poucos, no ritmo das braçadas: leva uns 4 segundos pra chegar na velocidade máxima.
- Soltando o botão a cadeira continua rolando e vai perdendo velocidade.
- Em alta velocidade o volante fica mais pesado, e curva fechada faz a cadeira derrapar pra fora (sai poeira das rodas). Alivie a curva ou solte um pouco pra recuperar a aderência.
- No gelo quase não tem aderência.

## Bichos

Macaco (modelo 3D), capivara, sapo, pinguim, tatu, preguiça, quati e tucano. Escolha no menu, em "Seu bicho", junto com a cor e o chapéu.

## Armas (das caixas com ?)

Cada caixa dá uma arma. As de tiro têm munição: quando acaba, dá pra pegar outra numa caixa.

- Metralhadora de tinta: 30 tiros, segure o botão.
- Escopeta de água: 6 tiros, espalha.
- Bazuca de confete: 3 tiros, explode.
- Canhão: 2 tiros. A bala vai em arco e um alvo vermelho no chão mostra onde ela cai: mire virando a cadeira (quanto mais rápido você anda, mais longe vai). Quem é pego perto da explosão voa muito longe.

Levar dano demais (uma bazuca, uma bexiga teleguiada ou uma rajada) derruba: a cadeira voa pra um lado e o bicho pro outro, e ele volta no mesmo ponto da pista depois de 2 segundos.

Armas de um uso:

- Bexiga d'água: atira pra frente e deixa o outro tonto.
- Torta na cara: o outro empurra fraquinho por uns segundos.
- Bomba de confete: explode e empurra quem estiver perto.
- Bexiga teleguiada: vai atrás de quem está na frente.
- Espuma escorregadia: fica pra trás, quem passar fica tonto.
- Turbo: acelera.
- Estrela: invencível e mais rápido por 6 segundos.

## Pista

Rampas listradas lançam a cadeira: use pra pular os buracos. Valas atravessam a pista inteira: só passa quem pega a rampa turbo azul no meio (os lados levam direto pra vala). Também tem subidas, trechos estreitos, curvas com espinhos e as armadilhas do Feijão (portão, hélice, cerca, catavento, bolas e barras de espinho).

## Arquivos

- `server.js`: o servidor (páginas e salas por WebSocket em `/ws`).
- `public/index.html`: o jogo.
- `public/modelos/macaco.glb`: o personagem.
- `public/sons/`: sons de água (BigSoundBank, domínio público).

O `public/index.html` foi gerado a partir do Feijão a Jato por um script (fica só na pasta local `.backup/tools/rodinha.js`, fora do Git). Daqui pra frente ele é editado direto.
