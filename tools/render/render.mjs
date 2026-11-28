// Renderiza as imagens ilustrativas de água (placeholders) e grava PNGs em tools/render/out.
// Uso: node tools/render/render.mjs [nome...]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { writeFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'out');
mkdirSync(out, { recursive: true });

// w/h finais; renderiza em 2x para suavizar as linhas (supersampling)
export const jobs = [
  { name: 'hero-noite',      scene: 0, w: 2400, h: 1000, world: 150, t: 3.1, seed: 2 },
  { name: 'hero-noite-m',    scene: 0, w: 1200, h: 900,  world: 150, t: 3.1, seed: 2 },
  { name: 'disco-a',         scene: 6, w: 640,  h: 640,  world: 60,  t: 1.7, seed: 4 },
  { name: 'disco-b',         scene: 6, w: 640,  h: 640,  world: 60,  t: 5.2, seed: 9 },
  { name: 'servico-spa',     scene: 3, w: 1400, h: 1050, world: 260, t: 2.4, seed: 3 },
  { name: 'servico-automacao', scene: 2, w: 1400, h: 1050, world: 170, t: 4.0, seed: 6 },
  { name: 'servico-manutencao', scene: 6, w: 1400, h: 1050, world: 110, t: 0.8, seed: 12 },
  { name: 'galeria-01',      scene: 1, w: 1000, h: 1250, world: 150, t: 2.0, seed: 5 },
  { name: 'galeria-02',      scene: 0, w: 1250, h: 1000, world: 160, t: 6.3, seed: 7 },
  { name: 'galeria-03',      scene: 5, w: 1200, h: 800,  world: 170, t: 1.2, seed: 8 },
  { name: 'galeria-04',      scene: 4, w: 1000, h: 1250, world: 150, t: 3.7, seed: 10 },
  { name: 'galeria-05',      scene: 3, w: 1000, h: 1000, world: 200, t: 5.5, seed: 11 },
  { name: 'galeria-06',      scene: 8, w: 1200, h: 800,  world: 140, t: 7.9, seed: 13 },
];

const only = process.argv.slice(2);
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage();
for (const j of jobs) {
  if (only.length && !only.includes(j.name)) continue;
  const W = j.w * 2, H = j.h * 2;
  const url = `file://${join(here, 'water.html')}?w=${W}&h=${H}&scene=${j.scene}&world=${j.world}&t=${j.t}&seed=${j.seed}`;
  await page.goto(url);
  await page.waitForFunction(() => window.done === true, null, { timeout: 120000 });
  const data = await page.evaluate(() => window.png);
  writeFileSync(join(out, `${j.name}.png`), Buffer.from(data.split(',')[1], 'base64'));
  console.log('ok', j.name);
}
await browser.close();
