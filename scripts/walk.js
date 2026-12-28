// Plays every path of a story, line by line, the way the game does. The build, the test and the picture list all use it.
const path = require('path'), fs = require('fs'), { pathToFileURL } = require('url'), { Story } = require('inkjs');
const web = p => path.join(__dirname, '../web', p);
const load = f => import(pathToFileURL(web(f)).href);

async function walk(json, { onLine = () => {}, onChoice = () => {}, onEnd = () => {} } = {}) {
  const P = await load('places.js'), there = n => fs.existsSync(web(`art/${n}.webp`)), fronts = fs.readdirSync(web('art/places')).map(f => 'places/' + f.replace('.webp', ''));
  const pictures = new Set(['places/title', ...P.players.map(p => `people/${p}-happy`)]), done = new Set(), arts = new Set();
  const draw = view => { for (const l of P.layersOf(view, fronts)) if (!l.who) pictures.add(l); else for (const p of l.pic.startsWith('you') ? P.players : ['']) pictures.add(`people/${l.pic.replace(/^you/, p)}-${P.mood(view, l.who)}`); };
  const go = (state, view, trail) => {
    const s = new Story(json); s.state.LoadJson(state);
    while (s.canContinue) {
      const text = s.Continue().trim(); if (!text) continue;
      const tags = P.tagsOf(s.currentTags); P.follow(view, tags); draw(view); onLine(text, tags, s.variablesState, view, trail);
      const show = tags.find(t => t[0] === 'show')?.[1]; if (show && !P.goods[view.bg]?.[show]) pictures.add('things/' + show);
      const photo = tags.find(t => t[0] === 'photo'); if (photo) ['photo', ...(photo[1] === '2' ? ['board'] : [])].forEach(n => pictures.add('things/' + n));
      if (tags.some(t => t[0] === 'toy' && t[1] === 'drawer')) ['envelope', 'note'].forEach(n => pictures.add('things/' + n));
    }
    if (!s.currentChoices.length) return onEnd(trail, s.variablesState);
    const cards = s.currentChoices.map(c => ({ text: c.text, ...Object.fromEntries(P.tagsOf(c.tags)) })), here = s.state.ToJson();
    onChoice(cards, Object.fromEntries(P.tagsOf(s.currentTags)), s.variablesState, trail);
    cards.forEach((c, i) => {
      if (c.art) arts.add(c.art);
      if (c.face) { const [who, m] = c.face.split('='); pictures.add(`people/${who}-${m}`); }
      const q = new Story(json); q.state.LoadJson(here); q.ChooseChoiceIndex(i); const now = q.state.ToJson();
      // two paths that arrive with the same money and memory go on in the same way, so only the first is played on
      const vars = JSON.stringify(q.variablesState._globalVariables ? [...q.variablesState._globalVariables].map(([k, v]) => [k, v.value]) : now), spot = q.state.callStack.currentElement?.currentPointer?.toString() + JSON.stringify([view.bg, view.cast, c.key]) + vars;
      if (done.has(spot)) return; done.add(spot); go(now, { ...structuredClone(view), moods: {}, chose: view.bg }, [...trail, c.key]);
    });
  };
  const luck = Object.keys(P.chances), starts = luck.reduce((all, k) => all.flatMap(x => [{ ...x, [k]: true }, { ...x, [k]: false }]), [{}]);
  for (const start of starts) { const s = new Story(json); for (const k in start) s.variablesState[k] = start[k]; go(s.state.ToJson(), P.fresh(), []); }
  for (const a of arts) if (!pictures.has('places/' + a)) pictures.add('things/' + a);
  return { pictures: [...pictures], missing: [...pictures].filter(p => !there(p)) };
}
module.exports = { walk, load, web };
