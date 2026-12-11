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

## Armas (das caixas com ?)

- Bexiga d'água: atira pra frente e deixa o outro tonto.
- Torta na cara: o outro empurra fraquinho por uns segundos.
- Bomba de confete: explode e empurra quem estiver perto.
- Bexiga teleguiada: vai atrás de quem está na frente.
- Espuma escorregadia: fica pra trás, quem passar fica tonto.
- Turbo: acelera.
- Estrela: invencível e mais rápido por 6 segundos.

## Arquivos

- `server.js`: o servidor (páginas e salas por WebSocket em `/ws`).
- `public/index.html`: o jogo.
- `public/modelos/macaco.glb`: o personagem.
- `public/sons/`: sons de água (BigSoundBank, domínio público).

O `public/index.html` foi gerado a partir do Feijão a Jato por um script (fica só na pasta local `.backup/tools/rodinha.js`, fora do Git). Daqui pra frente ele é editado direto.
