// What the player has at the end of the chapter, and the working behind each choice.
import { t } from './text.si.js';
import { el } from './game.js';
import { face } from './toys.js';

export function endPage(o) {
  const { panel } = o; panel.className = 'page'; panel.hidden = false; panel.scrollTop = 0;
  panel.replaceChildren(el('h1', { textContent: t.endTitle }), o.photo,
    el('div', { className: 'stats' }, el('div', {}, el('b', { textContent: t.rs(o.cash) }), t.left), el('div', {}, el('b', { textContent: t.rs(o.goal) }), t.needed)), el('h2', { textContent: t.more, className: 'push' }),
    el('button', { className: 'go b', disabled: !o.canUndo, onclick: o.undo }, t.undo, el('small', { textContent: t.undoNote })), el('button', { className: 'go', textContent: t.sums, onclick: () => sumsPage(o) }));
}
// One block for each choice in the chapter: every card with its working, the player's own and the best one marked.
function sumsPage({ panel, answers, restart }) {
  panel.scrollTop = 0;
  const block = a => [el('h1', { textContent: a.title }), ...a.cards.map(c => el('div', { className: 'sum' + (c.key === a.picked ? ' me' : '') }, face(c),
    el('div', {}, el('h3', { textContent: c.text }), ...c.work.split(';').map(x => el('p', { textContent: x.trim() })), ...(c.key === a.picked ? [el('mark', { textContent: t.yours })] : []), ...(c.pt === '2' ? [el('mark', { className: 'low', textContent: a.best ?? t.best })] : [])),
    el('div', { className: 'per' }, el('b', { textContent: c.result }), c.unit ?? '')))];
  panel.replaceChildren(...answers.flatMap(block), el('h2', { textContent: t.soon, className: 'push' }), el('button', { className: 'go', textContent: t.again, onclick: restart }));
}
