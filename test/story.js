// Plays every path of the story and checks the money, the tags, the pictures and the names.
const fs = require('fs'), path = require('path'), { Story } = require('inkjs');
const web = p => path.join(__dirname, '../web', p);
(async () => {
  const mod = async f => import('data:text/javascript,' + encodeURIComponent(fs.readFileSync(web(f), 'utf8')));
  const { places, usual } = await mod('places.js'), { names, sums } = await mod('text.si.js');
  const data = JSON.parse(fs.readFileSync(web('chapters/chapter1.json'))).story, want = { small: [280, 8, 1], big: [200, 10, 2], plastic: [40, 8, 0] }, seen = [];
  const pic = n => { if (!fs.existsSync(web(`art/${n}.webp`))) throw Error('missing picture ' + n); };
  const files = (who, mood) => (who === 'you' ? ['boy-bed', 'girl-bed'] : [who]).forEach(w => { pic(`people/${w}-${mood}`); pic(`people/${w}-${mood}-blink`); });
  Object.values(places).flat().filter(l => l[0] !== '@').forEach(pic); ['envelope', 'note', 'photo'].forEach(n => pic('things/' + n)); ['boy', 'girl'].forEach(w => pic(`people/${w}-happy`));
  const line = s => {
    const text = s.Continue().trim(), who = text.match(/^([A-Z]+):/)?.[1]; if (who && !names[who]) throw Error('no Sinhala name for ' + who);
    if (/[A-Za-z]/.test(text.replace(/^[A-Z]+:/, ''))) throw Error('English left in: ' + text);
    for (const tag of s.currentTags) { const [k, v = ''] = tag.split(/:(.*)/s); if (k === 'bg' && !places[v]) throw Error('no place ' + v); if (k === 'cast') v.split(',').filter(Boolean).forEach(w => files(w, usual[w])); if (k === 'mood') files(...v.split('=')); }
  };
  const walk = (state, key) => {
    const s = new Story(data); if (state) s.state.LoadJson(state); while (s.canContinue) line(s);
    if (!s.currentChoices.length) { const v = s.variablesState, got = [v.cash, v.lanterns, v.score]; if (String(got) !== String(want[key])) throw Error(`${key}: ${got}`); seen.push(key); return; }
    const here = s.state.ToJson(); s.currentChoices.forEach((c, i) => { const tag = k => c.tags.find(x => x.startsWith(k + ':'))?.slice(k.length + 1); if (!tag('sub')) throw Error('no small print'); pic('things/' + tag('art')); const q = new Story(data); q.state.LoadJson(here); q.ChooseChoiceIndex(i); walk(q.state.ToJson(), tag('key')); });
  };
  walk(); if (seen.length !== 3) throw Error('expected 3 paths');
  for (const s of sums) { const [cash, n] = want[s.key]; if ((1000 - cash) / n !== s.per) throw Error('answer page is wrong for ' + s.key); for (const l of s.lines) { const [a, b] = l.split('='); const v = eval(a.replace('×', '*').replace('÷', '/').replace('−', '-').replace(/(\d+)%/, '($1/100)')); if (Math.abs(v - b) > 1e-9) throw Error('wrong sum ' + l); } }
  console.log('all 3 paths are right:', seen.join(', '));
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
