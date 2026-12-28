// Turns the words in words.json into outlines, so that no picture needs a font installed. Run it only after changing words.json: node source/letters.mjs
// Uses Chrome through playwright-core (from ../gamecube.guide) and pdftocairo (from poppler). It opens no network connection.
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const here = import.meta.dirname, { chromium } = createRequire(join(here, '../../gamecube.guide/'))('playwright-core');
const words = JSON.parse(readFileSync(join(here, 'words.json'))), folder = mkdtempSync(join(tmpdir(), 'letters-')), out = {};
const font = f => `data:font/woff2;base64,${readFileSync(join(here, '../fonts', f)).toString('base64')}`;
const list = Object.entries(words).flatMap(([face, all]) => all.map(text => ({ face, text, family: face.replace(/ \d+$/, ''), weight: face.match(/\d+$/)[0] })));
const browser = await chromium.launch({ channel: 'chrome' }), page = await browser.newPage();
await page.setContent(`<style>@font-face{font-family:Fredoka;src:url(${font('fredoka.woff2')});font-weight:300 700}@font-face{font-family:Geist;src:url(${font('geist.woff2')});font-weight:100 900}@font-face{font-family:"Geist Mono";src:url(${font('geist-mono.woff2')});font-weight:100 900}@page{size:4000px 200px;margin:0}body{margin:0}svg{display:block;break-after:page}</style>${list.map(w => `<svg width="4000" height="200"><text x="20" y="130" font-family="${w.family}" font-weight="${w.weight}" font-size="100" letter-spacing="${w.family === 'Fredoka' ? -1 : 0}">${w.text}</text></svg>`).join('')}`);
await page.evaluate(() => document.fonts.ready);
const widths = await page.evaluate(() => [...document.querySelectorAll('text')].map(t => t.getComputedTextLength()));
await page.pdf({ path: join(folder, 'a.pdf'), preferCSSPageSize: true }); await browser.close();
for (const [i, w] of list.entries()) {
  const file = join(folder, `${i}.svg`); execFileSync('pdftocairo', ['-svg', '-f', i + 1, '-l', i + 1, join(folder, 'a.pdf'), file]);
  const svg = readFileSync(file, 'utf8'), page = +svg.match(/viewBox="0 0 ([\d.]+)/)[1], k = 4000 / page, glyphs = {};
  const move = (d, a, b, c, e, f, g) => { let n = 0, x; return d.replace(/-?[\d.]+(?:e-?\d+)?/g, v => { if (n++ % 2 === 0) { x = +v; return '\u0000'; } return `${((a * x + c * v + f) * k - 20).toFixed(2)} ${((b * x + e * v + g) * k - 130).toFixed(2)}`; }).replace(/\u0000\s*,?\s*/g, ''); };
  for (const [, id, d] of svg.matchAll(/<g id="(glyph[^"]+)">\s*<path d="([^"]*)"/g)) glyphs[id] = d;
  let d = '';
  for (const [, id, x, y] of svg.matchAll(/<use xlink:href="#(glyph[^"]+)" x="([\d.-]+)" y="([\d.-]+)"/g)) d += move(glyphs[id] ?? '', 1, 0, 0, 1, +x, +y);
  for (const [tag] of svg.replace(/<defs>[\s\S]*?<\/defs>/g, '').matchAll(/<path[^>]*>/g)) { const m = tag.match(/matrix\(([^)]*)\)/)?.[1].split(/[ ,]+/).map(Number) ?? [1, 0, 0, 1, 0, 0]; d += move(tag.match(/ d="([^"]*)"/)[1], ...m); }
  if (d.length < 50) throw new Error(`No outline for ${w.text}`);
  (out[w.face] ??= {})[w.text] = { width: +widths[i].toFixed(2), d: d.replace(/\s+/g, ' ').trim() };
}
writeFileSync(join(here, 'letters.json'), JSON.stringify(out, null, 1) + '\n'); console.log(list.length, 'words');
