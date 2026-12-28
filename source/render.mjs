// Renders the site's GameCube for Cubeaway's icons and pictures, with the camera and the light of the site's own icon, and without any lettering: node source/render.mjs
// It reads the built site in ../gamecube.guide/dist and changes nothing there. It serves that folder to Chrome on this computer only, and blocks everything else.
import { createServer } from 'node:http'; import { createRequire } from 'node:module'; import { existsSync, readFileSync } from 'node:fs'; import { extname, join } from 'node:path';
const here = import.meta.dirname, site = join(here, '../../gamecube.guide'), dist = join(site, 'dist'), { chromium } = createRequire(join(site, '/'))('playwright-core');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const server = createServer((q, r) => { const p = new URL(q.url, 'http://x').pathname, f = join(dist, p.endsWith('/') ? `${p}index.html` : p); if (!f.startsWith(dist) || !existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); r.end(readFileSync(f)); });
await new Promise(r => server.listen(0, '127.0.0.1', r)); const home = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ channel: 'chrome', args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
try {
  const c = await browser.newContext({ viewport: { width: 512, height: 512 }, deviceScaleFactor: 2, colorScheme: 'light', serviceWorkers: 'block' }), p = await c.newPage(); await c.route(u => u.origin !== home, r => r.abort());
  await p.goto(`${home}/explore/#explore/`); await p.waitForFunction(() => window.ready && !document.getElementById('boot'), null, { timeout: 40000 });
  await p.addStyleTag({ content: '.bar,aside,#stagebar,#tip,#boot,#share{display:none!important}body{display:block!important;padding:0!important}#view{height:100vh!important}html,body,#view{background:transparent!important}' });
  const hidden = await p.evaluate(() => { const n = new Set(); gc.root.traverse(m => { if (/:(\w*Ink|ink|inkGrey|emboss)$/.test(m.name)) { m.visible = false; n.add(m.name.split(':').pop()); } }); stage.floor.visible = false; stage.controls.enableDamping = false; return [...n]; });
  for (const [file, apart, eye, to] of [['gamecube.png', 0, [230 * .93, 51 + 184 * .93, 400 * .93], [0, 51, 0]], ['gamecube-apart.png', .36, [292, 262, 462], [0, 84, 0]]]) {
    await p.evaluate(([apart, eye, to]) => { gc.explode(apart); stage.controls.target.set(...to); stage.camera.position.set(...eye); stage.controls.update(); stage.draw(); }, [apart, eye, to]);
    await p.waitForTimeout(900); await p.screenshot({ path: join(here, file), omitBackground: true });
  }
  console.log('Hidden:', hidden.join(', '));
} finally { await browser.close(); server.close(); }
