// Servidor de teste parecido com hospedagem real (Vercel/Netlify): compressão brotli/gzip e cache.
// Uso: node servidor.mjs PASTA PORTA
import http from 'node:http';
import { readFileSync, statSync, existsSync } from 'node:fs';
import { join, extname, resolve, normalize } from 'node:path';
import { brotliCompressSync, gzipSync, constants } from 'node:zlib';
const [, , pasta = '.', porta = '4300'] = process.argv;
const raiz = resolve(pasta);
const tipos = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary' };
const cacheComp = new Map();
http.createServer((req, res) => {
  let caminho = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let arq = normalize(join(raiz, caminho));
  if (!arq.startsWith(raiz)) { res.writeHead(403); return res.end(); }
  if (existsSync(arq) && statSync(arq).isDirectory()) arq = join(arq, 'index.html');
  if (!existsSync(arq)) { res.writeHead(404); return res.end('404'); }
  const tipo = tipos[extname(arq)] || 'application/octet-stream';
  let corpo = readFileSync(arq); const cab = { 'Content-Type': tipo, 'Cache-Control': extname(arq) === '.html' ? 'no-cache' : 'public, max-age=86400' };
  const ae = req.headers['accept-encoding'] || '';
  if (/text|javascript|svg|json/.test(tipo)) {
    const chave = arq + statSync(arq).mtimeMs;
    if (/\bbr\b/.test(ae)) { corpo = cacheComp.get(chave + 'br') || brotliCompressSync(corpo, { params: { [constants.BROTLI_PARAM_QUALITY]: 11 } }); cacheComp.set(chave + 'br', corpo); cab['Content-Encoding'] = 'br'; }
    else if (/gzip/.test(ae)) { corpo = gzipSync(corpo, { level: 9 }); cab['Content-Encoding'] = 'gzip'; }
    cab.Vary = 'Accept-Encoding';
  }
  // vídeo: suporte a "Range" (o navegador pede pedaços)
  const range = req.headers.range;
  if (range && tipo === 'video/mp4') {
    const [ini, fimS] = range.replace('bytes=', '').split('-'); const i = +ini, f = fimS ? +fimS : corpo.length - 1;
    res.writeHead(206, { ...cab, 'Content-Range': `bytes ${i}-${f}/${corpo.length}`, 'Accept-Ranges': 'bytes', 'Content-Length': f - i + 1 });
    return res.end(corpo.subarray(i, f + 1));
  }
  cab['Content-Length'] = corpo.length;
  res.writeHead(200, cab); res.end(req.method === 'HEAD' ? undefined : corpo);
}).listen(+porta, () => console.log(`servindo ${raiz} em http://localhost:${porta}`));
