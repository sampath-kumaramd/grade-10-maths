// What the player has after the scene, and the working behind each choice.
import { t, sums } from './text.si.js';
import { el, art } from './game.js';

export function endPage(o) {
  const { panel, picked } = o; panel.className = 'page'; panel.hidden = false; panel.scrollTop = 0; const mine = sums.find(s => s.key === picked);
  panel.replaceChildren(el('h1', { textContent: t.endTitle }), el('img', { className: 'big', src: art('things/' + mine.art), alt: mine.name }),
    el('div', { className: 'stats' }, el('div', {}, el('b', { textContent: o.lanterns }), t.lanterns), el('div', {}, el('b', { textContent: t.rs(o.cash) }), t.left)), el('h2', { textContent: t.more, className: 'push' }),
    el('button', { className: 'go b', disabled: !o.canUndo, onclick: o.undo }, t.undo, el('small', { textContent: t.undoNote })), el('button', { className: 'go', textContent: t.sums, onclick: () => sumsPage(o) }));
}
function sumsPage({ panel, picked, restart }) {
  const low = Math.min(...sums.map(s => s.per)); panel.scrollTop = 0;
  panel.replaceChildren(el('h1', { textContent: t.sumsTitle }), ...sums.map(s => el('div', { className: 'sum' + (s.key === picked ? ' me' : '') }, el('img', { src: art('things/' + s.art), alt: '' }),
    el('div', {}, el('h3', { textContent: s.name }), ...s.lines.map(x => el('p', { textContent: x })), ...(s.key === picked ? [el('mark', { textContent: t.yours })] : []), ...(s.per === low ? [el('mark', { className: 'low', textContent: t.best })] : [])),
    el('div', { className: 'per' }, el('b', { textContent: t.rs(s.per) }), t.per))), el('h2', { textContent: t.soon, className: 'push' }), el('button', { className: 'go', textContent: t.again, onclick: restart }));
}
