// Rodinha Radical — servidor do jogo e das salas online.
// Serve os arquivos de ./public e faz o papel das salas por WebSocket em /ws:
// cada jogador manda o próprio "estado" (presence) e o servidor repassa pros outros da mesma sala.
const http = require('http');
const fs = require('fs');
const path = require('path');
const { WebSocketServer } = require('ws');

const PORT = process.env.PORT || 3001;
const PUBLIC = path.join(__dirname, 'public');
const MAX_POR_SALA = 24;
const MAX_ESTADO = 16 * 1024; // bytes de estado por jogador

const TIPOS = {
  '.html': 'text/html; charset=utf-8',
  '.mp3': 'audio/mpeg',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.glb': 'model/gltf-binary',
  '.ogg': 'audio/ogg',
  '.wav': 'audio/wav',
  '.m4a': 'audio/mp4',
};

// Peidos: o jogo pede /sons-lista e usa tudo o que estiver nessas pastas.
const AUDIO = /\.(mp3|ogg|wav|m4a)$/i;
function listarSons(pasta) {
  try { return fs.readdirSync(path.join(PUBLIC, 'sons', pasta)).filter((f) => AUDIO.test(f)).sort(); } catch { return []; }
}

const server = http.createServer((req, res) => {
  let url;
  try { url = decodeURIComponent((req.url || '/').split('?')[0]); } catch { res.writeHead(400); return res.end(); }
  if (url === '/sons-lista') {
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-cache' });
    return res.end(JSON.stringify({ curtos: listarSons('peidos-curtos'), longos: listarSons('peidos-longos') }));
  }
  if (url === '/') url = '/index.html';
  const arquivo = path.normalize(path.join(PUBLIC, url));
  if (!arquivo.startsWith(PUBLIC + path.sep)) { res.writeHead(403); return res.end(); }
  fs.readFile(arquivo, (erro, dados) => {
    if (erro) { res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }); return res.end('Não achei esse arquivo.'); }
    res.writeHead(200, {
      'Content-Type': TIPOS[path.extname(arquivo).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': url.startsWith('/sons/') && !url.startsWith('/sons/peidos-') ? 'public, max-age=86400' : 'no-cache',
    });
    res.end(dados);
  });
});

const wss = new WebSocketServer({ server, path: '/ws', maxPayload: 16 * 1024 });
const salas = new Map(); // nome -> Set de conexões
let contador = 0;

function enviar(ws, msg) {
  if (ws.readyState === 1) ws.send(msg);
}

wss.on('connection', (ws) => {
  ws.id = 'p' + (++contador).toString(36) + Math.random().toString(36).slice(2, 7);
  ws.estado = {};
  ws.sala = null;
  ws.vivo = true;
  ws.on('pong', () => { ws.vivo = true; });

  ws.on('message', (bruto) => {
    let m;
    try { m = JSON.parse(bruto); } catch { return; }
    if (!m || typeof m !== 'object') return;

    if (m.t === 'join' && !ws.sala && typeof m.room === 'string' && /^[a-z0-9][a-z0-9_.-]{0,47}$/.test(m.room)) {
      let sala = salas.get(m.room);
      if (!sala) { sala = new Set(); salas.set(m.room, sala); }
      if (sala.size >= MAX_POR_SALA) return enviar(ws, JSON.stringify({ t: 'full' }));
      ws.sala = m.room;
      sala.add(ws);
      const outros = [...sala].filter((o) => o !== ws).map((o) => ({ peer: o.id, presence: o.estado }));
      return enviar(ws, JSON.stringify({ t: 'hello', id: ws.id, peers: outros }));
    }

    if (m.t === 'p' && ws.sala && m.patch && typeof m.patch === 'object' && !Array.isArray(m.patch)) {
      const novo = { ...ws.estado };
      for (const k of Object.keys(m.patch)) {
        if (k === '__proto__' || k === 'constructor' || k === 'prototype') continue;
        if (m.patch[k] === null) delete novo[k]; else novo[k] = m.patch[k];
      }
      const texto = JSON.stringify(novo);
      if (texto.length > MAX_ESTADO) return;
      ws.estado = novo;
      const msg = `{"t":"up","peer":"${ws.id}","presence":${texto}}`;
      for (const o of salas.get(ws.sala) || []) if (o !== ws) enviar(o, msg);
    }
  });

  ws.on('close', () => {
    const sala = ws.sala && salas.get(ws.sala);
    if (!sala) return;
    sala.delete(ws);
    const msg = JSON.stringify({ t: 'left', peer: ws.id });
    for (const o of sala) enviar(o, msg);
    if (!sala.size) salas.delete(ws.sala);
  });
});

// derruba conexões mortas
setInterval(() => {
  for (const ws of wss.clients) {
    if (!ws.vivo) { ws.terminate(); continue; }
    ws.vivo = false;
    ws.ping();
  }
}, 30000);

const HOST = process.env.HOST || '0.0.0.0';
server.listen(PORT, HOST, () => {
  console.log(`Rodinha Radical rodando em http://${HOST}:${PORT} (abra http://localhost:${PORT} ou http://SEU-IP:${PORT})`);
});
