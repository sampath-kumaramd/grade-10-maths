// The screen where a player puts their own names into the story. The names are saved on this phone and go nowhere else.
import { t, asks } from './text.si.js';
import { el } from './game.js';

const KEY = 'rs1000.names';
const last = () => { try { return JSON.parse(localStorage.getItem(KEY)) ?? {}; } catch { return {}; } };
// Letters, vowel signs, numbers, spaces and . ' - only. The joiner \u200d is part of Sinhala spelling, as in ශ්‍රී.
export const tidy = s => s.normalize('NFC').replace(/[^\p{L}\p{M}\p{N}\u200d .'’-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 28).trim();

export function askNames({ panel, who, done }) {
  const old = last(), boxes = {};
  const rows = asks.map(a => {
    const picks = Array.isArray(a.picks) ? a.picks : a.picks[who], everyPick = [a.picks].flat().flatMap(p => Array.isArray(p) ? p : typeof p === 'string' ? [p] : Object.values(p).flat());
    const kept = old[a.key] && (picks.includes(old[a.key]) || !everyPick.includes(old[a.key])) ? old[a.key] : picks[0]; // a girl doesn't start with the boy's ready-made name
    const box = boxes[a.key] = el('input', { value: kept, maxLength: 28, id: 'ask-' + a.key, autocomplete: 'off', spellcheck: false, enterKeyHint: 'done', placeholder: picks[0] }); box.dataset.first = picks[0];
    const chips = picks.map(p => el('button', { textContent: p, onclick: () => { box.value = p; mark(); } }));
    const mark = () => chips.forEach(c => { c.ariaPressed = String(c.textContent === box.value.trim()); });
    box.oninput = mark; box.onfocus = () => box.select(); box.onkeydown = e => { if (e.key === 'Enter') box.blur(); }; mark();
    return el('div', { className: 'ask' }, el('label', { htmlFor: box.id, textContent: a.label }), box, el('div', { className: 'chips' }, ...chips));
  });
  const go = () => {
    const names = Object.fromEntries(Object.entries(boxes).map(([k, b]) => [k, tidy(b.value) || b.dataset.first]));
    try { localStorage.setItem(KEY, JSON.stringify(names)); } catch { /* private window: ask again next time */ }
    done(names);
  };
  panel.className = 'page names'; panel.hidden = false; panel.scrollTop = 0;
  panel.replaceChildren(el('h1', { textContent: t.namesTitle }), ...rows, el('p', { textContent: t.namesNote }), el('button', { className: 'go push', textContent: t.namesGo, onclick: go }));
}
