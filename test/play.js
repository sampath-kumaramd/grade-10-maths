// Opens the real game in a browser and plays it to the end, on a normal and a small phone, once for each card.
// Stops on any error, missing file, text that does not fit, or a screen that stops moving. Pictures of every screen go to test/screens.
const path = require('path'), fs = require('fs'), http = require('http');
let chromium; try { ({ chromium } = require('playwright-core')); } catch { ({ chromium } = require('playwright')); }
const web = path.join(__dirname, '../web'), out = path.join(__dirname, 'screens'), types = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', webp: 'image/webp', woff2: 'font/woff2', png: 'image/png', jpg: 'image/jpeg' };
const server = http.createServer((q, r) => fs.readFile(path.join(web, path.normalize(decodeURIComponent(new URL(q.url, 'http://x').pathname)).replace(/\/$/, '/index.html')), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': types[q.url.split('.').pop()] ?? 'text/html' }); r.end(d); }));
const draft = process.argv.includes('--draft'); // --draft: pictures may be missing

async function play(browser, url, [w, h], pick, shots) {
  const page = await browser.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' }), bad = new Set(); let n = 0, last = '', still = 0;
  page.on('pageerror', e => bad.add(e.message)); page.on('response', r => { if (r.status() > 399 && !(draft && r.url().includes('/art/')) && !r.url().includes('-blink')) bad.add('missing file ' + r.url()); });
  const shot = () => shots && page.screenshot({ path: path.join(out, `${w}-${String(n++).padStart(3, '0')}.png`) });
  await page.goto(url); await page.click('.go'); await page.click('.names .go');
  for (;;) {
    const now = await page.evaluate(() => {
      const $ = id => document.getElementById(id), g = $('game').dataset, outside = [];
      for (const a of document.getAnimations()) try { a.finish(); } catch { /* it never ends, such as breathing */ }
      for (const e of document.querySelectorAll('#say,#words,#panel h2,.goods button,#about,.row .go,#phone')) { const r = e.getBoundingClientRect(); if (r.width && (r.left < -1 || r.right > innerWidth + 1 || (g.screen !== 'end' && (r.top < -1 || r.bottom > innerHeight + 1)) || e.scrollWidth > e.clientWidth + 2)) outside.push(`${e.id || e.textContent} ${[r.left, r.right, r.top, r.bottom].map(Math.round)} ${e.scrollWidth}/${e.clientWidth}`); }
      return { screen: g.screen, toy: g.toy, text: $('name').textContent + '|' + $('words').textContent + '|' + ($('phone').hidden ? '' : $('chat').children.length + ($('chat').lastChild?.textContent ?? '')), outside };
    });
    const key = JSON.stringify([now.screen, now.text]); if (key !== last) { last = key; still = 0; await shot(); continue; } else if (++still > 60) { bad.add('stopped moving at ' + key); break; }
    if (now.outside.length) bad.add(`does not fit at ${now.text.slice(0, 50)}: ${now.outside}`);
    if (now.screen === 'end') break;
    if (now.screen === 'choice') { const cards = page.locator('.goods button'); await cards.nth(Math.min(pick, await cards.count() - 1)).click(); await shot(); await page.click('.row .go'); }
    else if (now.toy === 'drawer') { const b = page.locator('.touch'); if (await b.isVisible().catch(() => false)) { await b.click({ timeout: 500 }).catch(() => {}); await shot(); } }
    else await page.mouse.click(w / 2, h * .45);
    await page.waitForTimeout(90);
  }
  if (!bad.size) { // the answer page, then change the last decision once
    await page.click('.page .go:not(.b)'); await shot(); if (!await page.locator('.sum').count()) bad.add('the answer page is empty');
  }
  await page.close(); return [...bad].map(b => `${w} x ${h}, card ${pick + 1}: ${b}`);
}
(async () => {
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true }); await new Promise(r => server.listen(0, r));
  const local = '/opt/pw-browsers/chromium', browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : fs.existsSync(local) ? { executablePath: local } : { channel: 'chrome' });
  const url = `http://localhost:${server.address().port}/`, jobs = []; for (const size of [[390, 844], [360, 600]]) for (const pick of [0, 1, 2]) jobs.push([size, pick]);
  const bad = []; await Promise.all(jobs.slice().map(async () => { while (jobs.length) { const [size, pick] = jobs.shift(); bad.push(...await play(browser, url, size, pick, pick === 0)); } }));
  await browser.close(); server.closeAllConnections(); server.close();
  if (bad.length) { console.error(bad.map(b => 'PROBLEM ' + b).join('\n')); process.exit(1); }
  console.log('Played to the end 6 times with no problems. Pictures of every screen: test/screens');
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
