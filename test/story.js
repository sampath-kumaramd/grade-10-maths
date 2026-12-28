// Plays every path of every scene and checks the money, the sums, the tags, the pictures and the names.
const fs = require('fs'), path = require('path'), { Story } = require('inkjs'), { walk, load, web } = require('../scripts/walk.js');
const root = p => path.join(__dirname, '..', p), KNOWN = ['bg', 'cast', 'mood', 'day', 'title', 'money', 'phone', 'phoneoff', 'photo', 'toy', 'show', 'put', 'buzz', 'ok', 'night', 'rain', 'nowheeler', 'answers', 'bestword'], TOYS = ['drawer', 'cards'];
// What the first choice must leave: money, lanterns, hidden score.
const FIRST = { small: [280, 8, 1], big: [200, 10, 2], plastic: [40, 8, 0] };
const problems = new Set(), bad = m => problems.add(m);
(async () => {
  const { goods } = await load('places.js'), { names, asks, t } = await load('text.si.js');
  const scenes = fs.readdirSync(root('story/scenes')).filter(f => f.endsWith('.ink')).map(f => [f, fs.readFileSync(root('story/scenes/' + f), 'utf8').split('\n').filter(l => !l.trim().startsWith('//')).join('\n')]);
  const main = fs.readFileSync(root('story/chapter1.ink'), 'utf8');
  for (const [f, ink] of scenes) {
    if (!main.includes('INCLUDE scenes/' + f)) bad(`${f}: not listed in story/chapter1.ink`);
    for (const { key } of asks) if (new RegExp(`\\{${key}\\}[\\p{L}\\p{M}]`, 'u').test(ink)) bad(`${f}: a Sinhala ending is joined to {${key}}`);
  }
  for (const { key } of asks) if (!scenes.some(([, ink]) => ink.includes(`{${key}}`))) bad('this name is never used: ' + key);

  const page = fs.readFileSync(web('index.html'), 'utf8');
  if (page.split(`${t.game}<`).length !== 2 || !page.includes(`og:title" content="${t.game}"`)) bad('the name of the game is not the same everywhere: npm run name "new name"');

  const { story } = JSON.parse(fs.readFileSync(web('chapters/chapter1.json'))), keys = new Map(), ends = [];
  const sum = (line, where) => {
    const m = line.match(/^([\d\s.,()×÷+−%]+)=\s*([\d.,]+)$/); if (!m) return bad(`${where}: cannot read the sum "${line}"`);
    const v = Function('return ' + m[1].replace(/,/g, '').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/([\d.]+)\s*%/g, '($1/100)'))();
    if (Math.abs(v - +m[2].replace(/,/g, '')) > 1e-9) bad(`${where}: wrong sum "${line}", it makes ${v}`);
  };
  const { missing } = await walk(story, {
    onLine(text, tags, vars, view, trail) {
      const at = `"${text.slice(0, 40)}"`, who = text.match(/^([A-Z]+):/)?.[1];
      if (who && !names[who] && who !== 'FRIEND') bad('no Sinhala name for ' + who);
      if (/[A-Za-z]/.test(text.replace(/^[A-Z]+:/, ''))) bad('English left in ' + at);
      if (text.length > 150) bad(`too long for a small phone (${text.length} letters): ${at}`);
      if (vars.cash < 0) bad(`money below zero after ${trail.join(', ')}: ${at}`);
      for (const [k, v] of tags) {
        if (!KNOWN.includes(k)) bad(`unknown tag #${k} at ${at}`);
        if (k === 'toy' && !TOYS.includes(v)) bad(`unknown toy ${v} at ${at}`);
        if (k === 'mood' && !/^[a-z]+=[a-z]+$/.test(v)) bad(`write #mood:name=face at ${at}`);
        if (k === 'cast' && v && v !== true && v.split(',').some(x => !/^\s*[a-z]+(@(left|middle|right))?\s*$/.test(x))) bad(`cannot read #cast:${v} at ${at}`);
        if (k === 'put' && !goods[view.bg]?.[v]) bad(`no goods called ${v} in ${view.bg} at ${at}`);
      }
    },
    onChoice(cards, line, vars, trail) {
      const at = `choice "${cards.map(c => c.text).join(' / ')}"`;
      if (line.toy !== 'cards') bad(`${at}: put #toy:cards on the question`);
      if (!line.answers) bad(`${at}: no #answers title on the question`);
      if (cards.length < 2 || cards.length > 4) bad(`${at}: needs 2 to 4 cards`);
      if (cards.filter(c => c.pt === '2').length !== 1) bad(`${at}: exactly one card needs #pt:2`);
      for (const c of cards) {
        for (const k of ['sub', 'pt', 'key', 'work', 'result']) if (!c[k]) bad(`${at}: "${c.text}" has no #${k}`);
        if (!c.art && !c.big) bad(`${at}: "${c.text}" needs #art or #big`);
        if (keys.has(c.key) && keys.get(c.key) !== c.text) bad(`two cards use #key:${c.key}`); keys.set(c.key, c.text);
        (c.work ?? '').split(';').map(x => x.trim()).filter(Boolean).forEach(x => sum(x, at));
      }
    },
    onEnd(trail, v) { ends.push([trail.join(' > '), v.cash, v.lanterns, v.score]); },
  });
  if (missing.length) bad(`${missing.length} pictures are missing (npm run pictures lists them)`);

  for (const [pick, want] of Object.entries(FIRST)) { // the bookshop, up to the next choice or the end
    const s = new Story(story); while (s.canContinue) s.Continue(); s.ChooseChoiceIndex(s.currentChoices.findIndex(c => c.tags.includes('key:' + pick)));
    s.Continue(); const v = s.variablesState, got = [v.cash, v.lanterns, v.score]; if (String(got) !== String(want)) bad(`${pick} leaves ${got}, not ${want}`);
  }
  const own = new Story(story), mine = { player: 'Tharindu', friend: 'ශ්‍රීමාලි', village: 'Nuwara Eliya' }, first = Object.fromEntries(asks.map(a => [a.key, own.variablesState[a.key]])); // the player's own names, everywhere
  for (const k in mine) own.variablesState[k] = mine[k];
  let all = ''; while (own.canContinue || own.currentChoices.length) { if (own.canContinue) all += own.Continue(); else own.ChooseChoiceIndex(0); }
  for (const k in mine) if (!all.includes(mine[k]) || all.includes(first[k])) bad('the player\'s own name is not used everywhere: ' + k);

  if (problems.size) { console.error([...problems].map(p => 'PROBLEM ' + p).join('\n')); process.exit(1); }
  const cash = ends.map(e => e[1]); console.log(`${scenes.length} scenes are right. ${ends.length} endings, with Rs. ${Math.min(...cash)} to Rs. ${Math.max(...cash)}.`);
  if (process.argv.includes('--all')) ends.forEach(e => console.log(`${e[0]}: Rs. ${e[1]}, ${e[2]} lanterns, score ${e[3]}`));
})().catch(e => { console.error('FAILED', e); process.exit(1); });
