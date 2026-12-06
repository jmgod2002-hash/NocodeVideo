// Assemble la couverture (template + personnage) puis exporte le PNG 1640×924.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const dir = __dirname;
const svg = fs.readFileSync(path.join(dir, 'perso.svg'), 'utf8')
  .replace('<svg id="perso"', '<svg id="perso" style="--sweat:' + (process.env.POLO || '#2A2A2E') + '"');
const html = fs.readFileSync(path.join(dir, (process.env.T || 'template.html')), 'utf8').replace('<!--PERSO-->', svg);
fs.writeFileSync(path.join(dir, (process.env.OUT || 'couverture') + '.html'), html);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1640, height: 924 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(dir, (process.env.OUT || 'couverture') + '.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight + ' ' + f.style).join(' | ')));
  await p.locator('#cover').screenshot({ path: path.join(dir, (process.env.OUT || 'couverture') + '-facebook.png') });
  await p.evaluate(() => document.body.classList.add('show-safe'));
  await p.locator('#cover').screenshot({ path: path.join(dir, (process.env.OUT || 'couverture') + '-controle.png') });
  await b.close();
})();
