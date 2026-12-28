// The things a player can touch. Each toy gets what it needs and says when it is finished.
import { t } from './text.si.js';
import { el, art, cardArt } from './game.js';

// A card shows a picture, a few big words such as a price, or the words on the picture. A place on a card shows its middle part.
export const face = c => c.art ? el('span', { className: 'face' }, el('img', { src: art(cardArt(c.art)), alt: '' }), ...(c.big ? [el('b', { textContent: c.big })] : [])) : el('b', { className: 'bigword', textContent: c.big });

export const toys = {
  // Pull the drawer open, then open the envelope inside.
  drawer({ panel, stage, say, done }) {
    panel.className = 'clear'; panel.hidden = false; say.hidden = false;
    const button = el('button', { className: 'go touch', textContent: t.openDrawer }), zone = el('button', { className: 'drawerzone', tabIndex: -1, ariaHidden: 'true' }); panel.replaceChildren(zone, button);
    say.style.bottom = 'calc(110px + env(safe-area-inset-bottom))'; let step = 0;
    button.onclick = zone.onclick = () => {
      if (step === 0) { step = 1; stage.lastChild.hidden = false; say.hidden = true; button.textContent = t.openEnvelope; panel.append(el('img', { className: 'fly', src: art('things/envelope'), alt: '', id: 'fly' })); }
      else if (step === 1) { step = 2; button.hidden = true; const f = panel.querySelector('#fly'); f.src = art('things/note'); f.classList.add('note'); setTimeout(() => { f.className = 'fly up'; }, 1300); setTimeout(() => { say.style.bottom = ''; panel.className = ''; panel.hidden = true; done(); }, 1850); }
    };
  },

  // Two to four cards. Tap one to read its small print, work it out, then take it.
  cards({ panel, calc, stage, question, ok, cards, goods, setMood, pick }) {
    let chosen = null;
    const about = el('p', { id: 'about', textContent: '' }), take = el('button', { className: 'go', textContent: ok ?? t.ok, disabled: true, onclick: () => pick(chosen) });
    const buttons = cards.map(c => el('button', { ariaPressed: 'false', onclick: () => {
      chosen = c; buttons.forEach((b, i) => { b.ariaPressed = String(cards[i] === c); }); about.textContent = c.sub; take.disabled = false;
      if (cards.some(x => x.art in goods)) for (const name in goods) { const i = stage.querySelector(`[data-layer="${goods[name]}"]`); i.classList.toggle('dim', name !== c.art); i.classList.remove('pop'); void i.offsetWidth; if (name === c.art) i.classList.add('pop'); }
      if (c.face) setMood(...c.face.split('='));
    } }, face(c), c.text));
    const sum = el('button', { className: 'icon', ariaLabel: t.calc, onclick: () => calculator(calc) }); sum.innerHTML = '<svg width="32" height="36" viewBox="0 0 32 36" fill="#8c2412"><path d="M5 0h22a5 5 0 0 1 5 5v26a5 5 0 0 1-5 5H5a5 5 0 0 1-5-5V5a5 5 0 0 1 5-5Z"/><path fill="#ffe9b5" d="M5 5h22v8H5zM5 17h5v5H5zM13.500 17h5v5h-5zM22 17h5v5h-5zM5 26h5v5H5zM13.500 26h5v5h-5z"/><path fill="#ff5b9b" d="M22 26h5v5h-5z"/></svg>';
    panel.className = ''; panel.replaceChildren(el('h2', { textContent: question }), el('div', { className: 'goods n' + cards.length }, ...buttons), about, el('div', { className: 'row' }, sum, take)); panel.hidden = false;
    for (const b of buttons) for (let s = 15; s > 11.5 && b.scrollWidth > b.clientWidth; s -= .5) b.style.fontSize = s + 'px'; // a long word on a small phone
    // lift the picture so the counter stays above the panel, but never push the faces under the boxes at the top
    const s = stage.getBoundingClientRect(), hidden = s.top + s.height * .73 - panel.getBoundingClientRect().top, room = s.top + s.height * .243 - 82, lift = Math.min(hidden, room); if (lift > 0) stage.style.translate = `-50% calc(-50% - ${lift}px)`;
  },
};

export function calculate() { // a plain shop calculator, left to right
  let a = null, op = null, cur = '0', clean = true; const n = x => String(Math.round(x * 1e6) / 1e6);
  const work = () => { const b = +cur; return a === null ? b : op === '+' ? a + b : op === '−' ? a - b : op === '×' ? a * b : b ? a / b : NaN; };
  return k => {
    if (cur === 'NaN') { a = op = null; cur = '0'; clean = true; }
    if (/\d/.test(k)) { cur = clean || cur === '0' ? k : (cur + k).slice(0, 9); clean = false; }
    else if (k === 'C') { a = op = null; cur = '0'; clean = true; }
    else if (k === '.') { if (clean) cur = '0'; if (!cur.includes('.')) cur += '.'; clean = false; }
    else if (k === '%') { cur = n(a !== null && (op === '+' || op === '−') ? a * cur / 100 : cur / 100); clean = true; }
    else if (k === '=') { cur = n(work()); a = op = null; clean = true; }
    else { if (op && !clean) cur = n(work()); a = +cur; op = k; clean = true; }
    return cur === 'NaN' ? '—' : cur + (op && clean && k === op ? ' ' + op : '');
  };
}
function calculator(box) {
  const press = calculate(), out = el('output', { textContent: '0' }), keys = el('div');
  for (const k of ['7', '8', '9', '÷', '4', '5', '6', '×', '1', '2', '3', '−', '0', '.', '%', '+', 'x', 'C', '=']) keys.append(k === 'x' ? el('button', { className: 'x', textContent: t.close, onclick: () => { box.hidden = true; } }) : el('button', { textContent: k, className: k === '=' ? 'eq' : /[÷×−+%C]/.test(k) ? 'op' : '', onclick: () => { out.textContent = press(k); } }));
  box.replaceChildren(out, keys); box.hidden = false;
}
