# Feijão a Jato: servidor próprio

Este servidor entrega o jogo e cuida das salas online. Assim qualquer pessoa com o link joga, sem precisar de conta.

## Rodar no seu computador

Precisa do Node.js 18 ou mais novo.

```
cd servidor
npm install
npm start
```

Abra http://localhost:3000. Quem estiver no mesmo Wi-Fi entra por `http://SEU-IP:3000`. Para ver seu IP, rode `ipconfig` e procure o "Endereço IPv4".

## Jogar com gente de fora, sem instalar nada no servidor (rápido)

Com o `npm start` rodando, abra outro terminal e use um túnel da Cloudflare (instale o `cloudflared` antes):

```
cloudflared tunnel --url http://localhost:3000
```

Ele mostra um endereço `https://alguma-coisa.trycloudflare.com`. Abra esse endereço, crie a sala e mande o link da sala para a galera. O endereço muda toda vez que você rodar o túnel, e o jogo só funciona enquanto o seu computador estiver ligado com os dois comandos rodando.

## Deixar no ar de vez (Render, plano grátis)

1. Suba a pasta `servidor` para um repositório no GitHub.
2. No render.com: New, Web Service, escolha o repositório.
3. Build command: `npm install`. Start command: `npm start`.
4. Quando terminar, o Render dá um endereço `https://...onrender.com`. Esse é o link do jogo.

No plano grátis o servidor "dorme" depois de um tempo parado, e a primeira visita leva uns 30 a 50 segundos para acordar.

## Arquivos

- `server.js`: o servidor (páginas, sons e salas por WebSocket em `/ws`).
- `public/index.html`: o jogo.
- `public/sons/`: os sons dos peidos.

O jogo é o mesmo da página do claude.ai. Lá ele usa as salas do claude.ai; aqui usa o servidor.

## Sons

- **public/sons/peidos/**: solte aqui qualquer peido (mp3, ogg, wav ou m4a). O jogo pega todos e sorteia.
  Até 1 segundo vira peido de toque rápido; mais longo vira o peido de segurar o botão.
  Um arquivo com vários peidos separados por silêncio é cortado sozinho em vários.
- **public/sons/agua/**: sons de água corrente. A cada partida o jogo sorteia um e toca em loop, baixinho.
- **public/sons/peido-curto-1.mp3**: o som de quando o bicho faz cocô.
- Basta recarregar a página do jogo depois de colocar ou tirar arquivos; não precisa reiniciar o servidor.

O riacho (agua/riacho.mp3) e os splashes (bsb-splash-*.mp3) vêm do BigSoundBank (https://bigsoundbank.com), domínio público (CC0).
