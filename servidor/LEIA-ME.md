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

## Ligar em 0.0.0.0 (pra rede local)

O servidor já liga em `0.0.0.0` por padrão, ou seja, aceita conexões de qualquer computador da rede, não só do seu. É só rodar:

```
cd servidor
node server.js
```

Ele mostra `Feijão a Jato rodando em http://0.0.0.0:3000`. Para escolher o endereço ou a porta na mão, use as variáveis `HOST` e `PORT`:

PowerShell:
```
$env:HOST="0.0.0.0"; $env:PORT="3000"; node server.js
```

Prompt de comando (cmd):
```
set HOST=0.0.0.0 && set PORT=3000 && node server.js
```

Git Bash, Linux ou Mac:
```
HOST=0.0.0.0 PORT=3000 node server.js
```

Depois mande para a galera o endereço `http://SEU-IP:3000` (o "Endereço IPv4" do `ipconfig`, por exemplo `http://192.168.33.23:3000`).

Se os outros computadores não conseguirem abrir, o Firewall do Windows provavelmente está bloqueando. Na primeira vez que o Node roda, o Windows pergunta se pode liberar o acesso: marque "Redes privadas" e confirme. Se você já negou, libere a porta num PowerShell aberto como administrador:

```
New-NetFirewallRule -DisplayName "Feijao a Jato 3000" -Direction Inbound -Protocol TCP -LocalPort 3000 -Action Allow -Profile Private
```

Deixe o terminal aberto enquanto estiverem jogando: fechou a janela, o servidor desliga.

## Jogar com gente de fora, sem instalar nada no servidor (rápido)

Com o `npm start` rodando, abra outro terminal e use um túnel da Cloudflare (instale o `cloudflared` antes):

```
cloudflared tunnel --url http://localhost:3000
```

Ele mostra um endereço `https://alguma-coisa.trycloudflare.com`. Abra esse endereço, crie a sala e mande o link da sala para a galera. O endereço muda toda vez que você rodar o túnel, e o jogo só funciona enquanto o seu computador estiver ligado com os dois comandos rodando.

## Deixar no ar de vez (Render, plano grátis)

O jeito mais fácil: o repositório já tem o arquivo `render.yaml` na raiz, com tudo configurado (pasta `servidor`, `npm install`, `node server.js`, plano grátis). No render.com, clique em **New > Blueprint**, escolha o repositório e confirme. Se preferir configurar na mão, siga os passos abaixo.

1. Suba a pasta `servidor` para um repositório no GitHub.
2. No render.com: New, Web Service, escolha o repositório.
3. Root Directory: `servidor`. Build command: `npm install`. Start command: `node server.js`. Instance type: Free.
4. Quando terminar, o Render dá um endereço `https://...onrender.com`. Esse é o link do jogo.

No plano grátis o servidor "dorme" depois de um tempo parado, e a primeira visita leva uns 30 a 50 segundos para acordar.

## Arquivos

- `server.js`: o servidor (páginas, sons e salas por WebSocket em `/ws`).
- `public/index.html`: o jogo.
- `public/sons/`: os sons do jogo.
- `public/sons/peidos-curtos/`: peidos de toque rápido. Coloque quantos quiser (mp3, ogg, wav ou m4a).
- `public/sons/peidos-longos/`: peidos de segurar o botão. Mesmo esquema.

O jogo sorteia entre os arquivos dessas duas pastas. Depois de colocar ou tirar um arquivo, é só recarregar a página, sem reiniciar o servidor.

O jogo é o mesmo da página do claude.ai. Lá ele usa as salas do claude.ai; aqui usa o servidor.

## Sons

Os arquivos `bsb-*.mp3` em `public/sons/` vêm do BigSoundBank (https://bigsoundbank.com) e são de domínio público (CC0):
riacho (Small Stream #0823) e splashes (Splash Big #1519, Splash Small #1529).
