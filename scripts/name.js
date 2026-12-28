// Changes the name of the game everywhere: npm run name "new name". It also draws web/share.jpg, the picture shown when the link is shared.
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url'), web = p => path.join(__dirname, '../web', p);
let chromium; try { ({ chromium } = require('playwright-core')); } catch { ({ chromium } = require('playwright')); }
(async () => {
  const name = process.argv[2]?.trim(); if (!name || /['"<>\\]/.test(name)) throw Error('write the name in quotes: npm run name "new name"');
  const { t } = await import(pathToFileURL(web('text.si.js')).href);
  for (const f of ['text.si.js', 'index.html']) fs.writeFileSync(web(f), fs.readFileSync(web(f), 'utf8').replaceAll(t.game, name));
  const local = '/opt/pw-browsers/chromium', b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : fs.existsSync(local) ? { executablePath: local } : { channel: 'chrome' }), page = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const data = (f, type) => `data:${type};base64,` + fs.readFileSync(web(f)).toString('base64');
  await page.setContent(`<style>@font-face{font-family:G;src:url(${data('fonts/gemunu-libre-sinhala-700-normal.woff2', 'font/woff2')})}@font-face{font-family:L;src:url(${data('fonts/gemunu-libre-latin-700-normal.woff2', 'font/woff2')})}
    body{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:url(${data('art/places/title.webp', 'image/webp')}) 50% 28%/1200px}img{position:absolute;height:1150px;bottom:-560px;left:-10px}
    h1{position:absolute;left:470px;right:20px;top:60px;height:510px;margin:0;display:grid;align-content:center;font:700 118px/1.05 G,L;text-align:center;color:#fff;-webkit-text-stroke:18px #8a1550;paint-order:stroke fill}</style><img src="${data('art/people/boy-happy.webp', 'image/webp')}"><h1></h1>`);
  await page.evaluate(async n => { const h = document.querySelector('h1'); h.textContent = n; await document.fonts.ready; await new Promise(r => setTimeout(r, 300)); for (let s = 118; s > 40 && (h.scrollWidth > h.clientWidth || h.scrollHeight > 510); s -= 4) h.style.fontSize = s + 'px'; }, name);
  await page.screenshot({ path: web('share.jpg'), type: 'jpeg', quality: 84 }); await b.close(); console.log('The game is now called', name);
})().catch(e => { console.error(e.message); process.exit(1); });
