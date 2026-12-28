// The game: reads the story one line at a time and shows it. It knows nothing about Chapter 1 itself.
import { places, players, usual, faces, swings } from './places.js';
import { names, t } from './text.si.js';
import { toys, goodsAt } from './toys.js';
import { endPage } from './end.js';
import { askNames } from './names.js';

const $ = id => document.getElementById(id), GOAL = 4500, SAVE = 'rs1000.save';
const colours = { AMMA: '#0f8f70', THATHTHA: '#d9641a', SHEHAN: '#e81566', SIRIPALA: '#2d5bc4', YOU: '#6a35d5' };
export const art = n => `art/${n}.webp`;
export const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;

let story, version, chapter, player, view, busy = false, undoState = null, picked = null;
const fresh = () => ({ bg: '', cast: [], moods: {}, day: 0, money: false, phone: false, chat: [], cash: 1000 });

// ---------- saving on this phone ----------
const load = () => { try { const s = JSON.parse(localStorage.getItem(SAVE)); return s?.version === version && players.includes(s.player) ? s : null; } catch { return null; } };
const save = () => { try { localStorage.setItem(SAVE, JSON.stringify({ version, player, view, picked, undoState, ink: story.state.ToJson() })); } catch { /* private window: play on without saving */ } };
const forget = () => { try { localStorage.removeItem(SAVE); } catch { /* nothing saved */ } };

// ---------- pictures ----------
const person = who => who === 'you' ? player : who === 'you-bed' ? player + '-bed' : who;
const mood = who => view.moods[who] ?? usual[who];
function drawPlace() {
  const s = $('stage'); s.replaceChildren(); s.style.translate = '';
  for (const layer of places[view.bg]) {
    if (layer[0] === '@') {
      const id = layer.slice(1), who = id.replace('-bed', ''); if (!view.cast.includes(who)) continue;
      const box = el('div', { className: 'who' }); box.dataset.who = who; box.dataset.pic = person(id); s.append(box); setFace(box);
    } else {
      const im = el('img', { src: art(layer), alt: '' }); im.dataset.layer = layer; s.append(im);
      if (swings[layer]) { im.className = 'hang'; im.style.setProperty('--x', swings[layer][0] + '%'); }
    }
  }
  if (view.bg === 'shop') s.lastChild.hidden = !view.plastic;
  if (view.bg === 'drawer') s.lastChild.hidden = view.money === false;
  s.classList.remove('enter'); void s.offsetWidth; s.classList.add('enter');
}
function setFace(box) {
  const m = mood(box.dataset.who); if (box.dataset.mood === m) return; box.dataset.mood = m;
  const p = `people/${box.dataset.pic}-${m}`; box.replaceChildren(el('img', { src: art(p), alt: '' }), el('img', { src: art(p + '-blink'), alt: '', className: 'blink' }));
}
export const setMood = (who, m) => { view.moods[who] = m; const b = $('stage').querySelector(`[data-who=${who}]`); if (b) setFace(b); };
if (!calm) setInterval(() => { const all = document.querySelectorAll('.who'), b = all[Math.random() * all.length | 0]; if (b) { b.classList.add('shut'); setTimeout(() => b.classList.remove('shut'), 130); } }, 1300);
async function preload() { // the first screen first, then the rest in story order, a few at a time
  await Promise.all([...$('stage').querySelectorAll('img')].map(i => i.decode().catch(() => {})));
  const list = Object.values(places).flat().flatMap(l => l[0] !== '@' ? [l] : faces[l.slice(1)].flatMap(m => (l === '@you-bed' ? players.map(p => p + '-bed') : [l.slice(1)]).map(w => `people/${w}-${m}`)));
  list.push('things/photo', 'things/envelope', 'things/note', 'things/pack', 'things/bigpack', 'things/plastic');
  const one = async () => { while (list.length) { const i = new Image(); i.src = art(list.shift()); await i.decode().catch(() => {}); } };
  for (let n = 0; n < 4; n++) one();
}

// touch a lantern and it swings
$('game').addEventListener('pointerdown', e => {
  if (view?.bg !== 'shop' || e.target.closest('button,#panel,#calc,#say')) return;
  const r = $('stage').getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 100, y = (e.clientY - r.top) / r.height * 100;
  for (const [layer, [cx, cy, size]] of Object.entries(swings)) if (Math.abs(x - cx) < size / 2 && Math.abs(y - cy) < size / 2) {
    const im = $('stage').querySelector(`[data-layer="${layer}"]`); im.classList.remove('poke'); void im.offsetWidth; im.classList.add('poke'); im.onanimationend = () => im.classList.remove('poke'); touched = true;
  }
});
let touched = false;

// ---------- top bar ----------
let rolling;
function hud() {
  $('day').hidden = !view.day; $('day').textContent = t.day(view.day); $('money').hidden = !view.money || view.phone; $('goal').textContent = `${t.goal} ${t.rs(GOAL)}`;
  const from = view.cash, to = story.variablesState.cash; view.cash = to; cancelAnimationFrame(rolling);
  const t0 = performance.now(), len = from === to || calm ? 1 : 900;
  const step = now => { const k = Math.min(1, Math.max(0, (now - t0) / len)); $('cash').textContent = t.rs(Math.round(from + (to - from) * k)); if (k < 1) rolling = requestAnimationFrame(step); };
  step(t0 + (len === 1 ? 1 : 0)); if (len > 1) rolling = requestAnimationFrame(step); $('bar').style.width = Math.min(100, to / GOAL * 100) + '%';
}

// ---------- one line of the story ----------
const tagsOf = list => (list ?? []).map(s => { const i = s.indexOf(':'); return i < 0 ? [s.trim(), true] : [s.slice(0, i).trim(), s.slice(i + 1).trim()]; });
const lineNow = () => story.currentText.trim().replace(/රු\. /g, 'රු.\u00a0'); // keep රු. and its number on one line
function next() {
  if (!story.canContinue) return story.currentChoices.length ? choose() : finish();
  story.Continue(); const text = lineNow(); if (!text) return next();
  show(text, tagsOf(story.currentTags), true);
}
function show(text, tags, isNew) {
  const has = k => tags.find(x => x[0] === k)?.[1], old = view.bg;
  if (isNew) {
    if (has('bg')) { view.bg = has('bg'); view.moods = {}; }
    if (has('cast') !== undefined) view.cast = has('cast') === true ? [] : has('cast').split(',').map(s => s.trim()).filter(Boolean);
    for (const [k, v] of tags) if (k === 'mood') { const [w, m] = v.split('='); view.moods[w] = m; }
    if (has('day')) view.day = +has('day'); if (has('money')) view.money = true;
    if (has('phone')) view.phone = true; if (has('phoneoff')) view.phone = false;
  }
  if (view.bg !== old || !isNew) drawPlace(); else document.querySelectorAll('.who').forEach(setFace);
  const [, who, words] = text.match(/^([A-Z]+):\s*(.*)$/s) ?? [, '', text], onPhone = who === 'UNKNOWN' && view.phone;
  if (isNew && onPhone) view.chat.push({ text: words }); if (isNew && has('photo')) view.chat.push({ photo: 'things/photo' });
  $('phone').hidden = !view.phone; $('phone').classList.toggle('low', !onPhone); $('caller').textContent = names.UNKNOWN;
  $('chat').replaceChildren(...view.chat.slice(-4).map(m => m.photo ? el('img', { src: art(m.photo), alt: '' }) : el('p', { textContent: m.text })));
  hud(); $('panel').hidden = true;
  $('say').hidden = onPhone; $('next').ariaLabel = t.next;
  if (!onPhone) {
    $('name').textContent = who === 'YOU' ? story.variablesState.player : names[who] ?? ''; $('name').style.setProperty('--c', colours[who] ?? '');
    $('words').replaceChildren(...words.split(' ').flatMap((w, i) => [Object.assign(el('span', { textContent: w }), { style: `animation-delay:${i * 45}ms` }), ' ']));
    const box = who && $('stage').querySelector(`[data-who=${who.toLowerCase()}]`); if (box) { box.classList.remove('talk'); void box.offsetWidth; box.classList.add('talk'); }
  }
  if (view.bg === 'shop' && has('show') === 'plastic') { view.plastic = true; $('stage').querySelector(`[data-layer="${goodsAt.plastic}"]`).hidden = false; }
  if (view.bg === 'shop' && (has('show') || !picked)) for (const [name, layer] of Object.entries(goodsAt)) { // light up what is being talked about
    const i = $('stage').querySelector(`[data-layer="${layer}"]`); i.classList.toggle('dim', !!has('show') && has('show') !== name); i.classList.toggle('pop', has('show') === name);
  }
  if (has('buzz')) { $('stage').classList.add('shake'); setTimeout(() => $('stage').classList.remove('shake'), 800); }
  if (isNew && has('title')) { $('card').replaceChildren(el('span', { textContent: t.day(view.day) }), el('b', { textContent: has('title') })); $('card').classList.remove('on'); void $('card').offsetWidth; $('card').classList.add('on'); hold(1500); }
  else hold(260);
  $('game').dataset.screen = 'story'; const toy = has('toy'); $('game').dataset.toy = toy ?? '';
  if (isNew) save();
  if (toy === 'drawer') { busy = true; toys.drawer({ panel: $('panel'), stage: $('stage'), say: $('say'), done: () => { busy = false; next(); } }); }
}
let holdTimer; const hold = ms => { busy = true; clearTimeout(holdTimer); holdTimer = setTimeout(() => { if ($('game').dataset.toy !== 'drawer') busy = false; }, calm ? Math.min(ms, 260) : ms); };

function choose() {
  $('say').hidden = true; $('game').dataset.screen = 'choice';
  const goods = story.currentChoices.map((c, index) => ({ index, text: c.text, ...Object.fromEntries(tagsOf(c.tags)) }));
  toys.packs({ panel: $('panel'), calc: $('calc'), stage: $('stage'), question: $('words').textContent.trim(), goods, setMood, pick: g => {
    if (busy) return; undoState ??= { ink: story.state.ToJson(), view: structuredClone(view), used: false }; picked = g.key; $('panel').hidden = true; $('calc').hidden = true; $('stage').style.translate = '';
    story.ChooseChoiceIndex(g.index); view.moods = {}; next();
  } });
}
function finish() {
  $('game').dataset.screen = 'end'; $('say').hidden = $('phone').hidden = true; $('hud').hidden = true; save();
  endPage({ panel: $('panel'), picked, cash: story.variablesState.cash, lanterns: story.variablesState.lanterns, canUndo: !undoState.used,
    undo: () => { undoState.used = true; story.state.LoadJson(undoState.ink); view = structuredClone(undoState.view); view.cash = story.variablesState.cash; $('hud').hidden = false; $('panel').className = ''; show(lineNow(), tagsOf(story.currentTags), false); choose(); save(); },
    restart: () => { forget(); title(); } });
}

// ---------- moving on ----------
function tap(e) {
  if ($('game').dataset.screen !== 'story' || e?.target.closest?.('#panel,#calc')) return; if (touched) { touched = false; return; }
  if (busy) return; next();
}
$('game').addEventListener('click', tap);
addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && !e.repeat && !e.target.closest('button,input')) { e.preventDefault(); tap(); } });

// ---------- first screen ----------
function begin(who) { $('game').dataset.screen = 'names'; askNames({ panel: $('panel'), who, done: mine => start(who, mine) }); }
function start(who, mine) {
  player = who; story = new inkjs.Story(chapter); for (const k in mine) story.variablesState[k] = mine[k];
  view = fresh(); picked = undoState = null; open(); next();
}
function open() { $('panel').hidden = true; $('panel').className = ''; $('hud').hidden = false; }
function resume(s) { ({ player, view, picked, undoState } = s); story = new inkjs.Story(chapter); story.state.LoadJson(s.ink); open(); if (!story.canContinue && !story.currentChoices.length) { drawPlace(); finish(); } else show(lineNow(), tagsOf(story.currentTags), false); }
function title() {
  view = { bg: 'title', cast: [], moods: {} }; drawPlace(); $('stage').append(...players.map(who => el('img', { src: art(`people/${who}-happy`), alt: '', className: players.length === 1 ? 'alone' : '' })));
  $('hud').hidden = $('say').hidden = $('phone').hidden = true; $('game').dataset.screen = 'title'; const s = load(), p = $('panel'); p.hidden = false; p.className = 'start';
  const pick = (who, side) => { const b = el('button', { className: 'pick', ariaLabel: t[who], onclick: () => begin(who), tabIndex: -1 }); b.style[side] = 0; return b; };
  const many = players.length > 1;
  p.replaceChildren(el('h1', { textContent: t.game }), ...(many ? [pick('boy', 'left'), pick('girl', 'right')] : []), el('div', { className: 'foot' },
    ...(s ? [el('button', { className: 'go all', textContent: t.resume, onclick: () => resume(s) })] : many ? [el('p', { textContent: t.who })] : []),
    ...players.map(who => el('button', { className: many ? 'go b' : s ? 'go b all' : 'go all', textContent: many ? t[who] : s ? t.again : t.start, onclick: () => begin(who) }))));
}
const data = await (await fetch('chapters/chapter1.json')).json(); version = data.version; chapter = data.story; title(); preload();
