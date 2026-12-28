// The screen where a player puts their own names into the story. The names are saved on this phone and go nowhere else.
import { t, asks } from './text.si.js';
import { el } from './game.js';

const KEY = 'rs1000.mynames';
const last = () => { try { return JSON.parse(localStorage.getItem(KEY)) ?? {}; } catch { return {}; } };
// Letters, vowel signs, numbers, spaces and . ' - only. The joiner \u200d is part of Sinhala spelling, as in ශ්‍රී.
export const tidy = s => s.normalize('NFC').replace(/[^\p{L}\p{M}\p{N}\u200d .'’-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 28).trim();

export function askNames({ panel, who, done }) {
  const old = last(), boxes = {}, hint = a => a.hint[who] ?? a.hint;
  const rows = asks.map(a => {
    const box = boxes[a.key] = el('input', { value: old[a.key] ?? '', maxLength: 28, id: 'ask-' + a.key, autocomplete: 'off', spellcheck: false, enterKeyHint: 'done', placeholder: t.eg(hint(a)) });
    box.onkeydown = e => { if (e.key === 'Enter') box.blur(); };
    return el('div', { className: 'ask' }, el('label', { htmlFor: box.id, textContent: a.label }), box);
  });
  const go = () => {
    const typed = Object.fromEntries(asks.map(a => [a.key, tidy(boxes[a.key].value)]).filter(([, v]) => v));
    try { localStorage.setItem(KEY, JSON.stringify(typed)); } catch { /* private window: ask again next time */ }
    done({ ...Object.fromEntries(asks.map(a => [a.key, hint(a)])), ...typed }); // an empty box uses the name shown in grey
  };
  panel.className = 'page names'; panel.hidden = false; panel.scrollTop = 0;
  panel.replaceChildren(el('h1', { textContent: t.namesTitle }), ...rows, el('p', { textContent: t.namesNote }), el('button', { className: 'go push', textContent: t.namesGo, onclick: go }));
}
