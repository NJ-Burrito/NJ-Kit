// A local server that answers Range requests, so a film on a page can be jumped in. node range_server.cjs <folder> [port] [base]
// base is a plain name (NJ-Kit), for a site that lives in /NJ-Kit/. No slash: Git Bash would turn /NJ-Kit into a Windows path.
const http = require('http'), fs = require('fs'), path = require('path');
const [root, port = '8791', name = ''] = [path.resolve(process.argv[2] || '.'), ...process.argv.slice(3)];
const base = name && '/' + name.replace(/^\/|\/$/g, '');
const TYPE = { html: 'text/html; charset=utf-8', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', gif: 'image/gif', ico: 'image/x-icon', webm: 'video/webm', mp4: 'video/mp4', mp3: 'audio/mpeg', woff2: 'font/woff2', json: 'application/json', txt: 'text/plain; charset=utf-8' };
http.createServer((req, res) => {
  let p; try { p = decodeURIComponent(req.url.split('?')[0]); } catch { res.writeHead(400); return res.end(); }
  if (base && p.startsWith(base)) p = p.slice(base.length) || '/';
  let file = path.join(root, p); if (p.endsWith('/')) file = path.join(file, 'index.html');
  if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(403); return res.end(); }
  let size; try { const s = fs.statSync(file); if (!s.isFile()) throw 0; size = s.size; } catch {
    const page = path.join(root, '404.html'); res.writeHead(404, { 'content-type': TYPE.html }); return res.end(fs.existsSync(page) ? fs.readFileSync(page) : 'not found'); }
  const head = { 'content-type': TYPE[path.extname(file).slice(1).toLowerCase()] || 'application/octet-stream', 'accept-ranges': 'bytes' };
  const r = /^bytes=(\d+)-(\d*)$/.exec(req.headers.range || '');
  if (!r) { res.writeHead(200, { ...head, 'content-length': size }); return fs.createReadStream(file).pipe(res); }
  const from = +r[1], to = Math.min(r[2] ? +r[2] : size - 1, size - 1);
  if (from > to) { res.writeHead(416, { 'content-range': `bytes */${size}` }); return res.end(); }
  res.writeHead(206, { ...head, 'content-range': `bytes ${from}-${to}/${size}`, 'content-length': to - from + 1 }); fs.createReadStream(file, { start: from, end: to }).pipe(res);
}).listen(+port, '127.0.0.1', () => console.log(`http://127.0.0.1:${port}${base}/`));
