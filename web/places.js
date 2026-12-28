// What stands where. A new place needs nothing here: "#bg:yard" shows places/yard, then the people, then places/yard-front if there is one.
// Add a place only when it has more than that. Back to front; "@name" is where that person's picture goes, already in position,
// and "@" is where everybody else stands. Without "@" they stand just behind the front part.
export const places = {
  title:   ['places/title'],
  bedroom: ['places/bedroom', '@you-bed', 'places/bedroom-front'],
  kitchen: ['places/kitchen', '@amma', '@thaththa', 'places/kitchen-front'],
  drawer:  ['places/drawer-closed', 'places/drawer-open'],
  shop:    ['places/shop', '@siripala', 'places/shop-front', 'things/shop-packs', 'things/shop-bigpack', 'things/lantern-a', 'things/lantern-b', 'things/lantern-c', '@shehan', 'things/shop-plastic'],
  lane:    ['places/title', '@'],
  yard:    ['places/yard', 'things/wheeler', '@'], // #nowheeler takes the three-wheeler away
  junction: ['places/junction', '@', 'places/kitchen-front', 'things/lantern-a', 'things/lantern-c'],
};
// Things that light up with #show:name or when their card is tapped. The ones in "later" stay hidden until #put:name.
export const goods = { shop: { pack: 'things/shop-packs', bigpack: 'things/shop-bigpack', plastic: 'things/shop-plastic' } };
export const later = ['plastic'];
// Who the player can be. Add 'girl' when her pictures match the new style: girl-happy and the three girl-bed ones.
export const players = ['boy'];
// The face a person shows until the story says otherwise. Everybody else starts with "neutral".
export const usual = { amma: 'worried', thaththa: 'worried', nangi: 'happy', nizam: 'happy', vanman: 'grin' };
// Lanterns that swing when touched: where they hang, as % of the stage (x, y of the middle, size), and where the string starts.
export const swings = { 'things/lantern-a': [38, 16, 13], 'things/lantern-b': [50, 26, 13], 'things/lantern-c': [63, 20, 13] };
// Luck, decided once when a player starts: the story variable and its chance, such as { rain: .6 }. The test plays both ways.
export const chances = { rain: .6 };

// ---------- the same rules for the game, the build and the test ----------
export const tagsOf = list => (list ?? []).map(s => { const i = s.indexOf(':'); return i < 0 ? [s.trim(), true] : [s.slice(0, i).trim(), s.slice(i + 1).trim()]; });
export const fresh = () => ({ bg: '', cast: [], spots: {}, moods: {}, put: [], night: false, rain: false, hide: [], day: 0, money: false, phone: false, chat: [], cash: 0 });
export const mood = (view, who) => view.moods[who] ?? usual[who] ?? 'neutral';
export function follow(view, tags) { // what one line changes on the screen
  const has = k => tags.find(x => x[0] === k)?.[1];
  if (has('bg')) { view.bg = has('bg'); view.moods = {}; view.night = view.rain = false; view.hide = []; view.phone = false; }
  if (has('night')) view.night = true; if (has('rain')) view.rain = true; if (has('nowheeler')) view.hide.push('things/wheeler');
  if (has('cast') !== undefined) {
    const list = has('cast') === true ? [] : has('cast').split(',').map(s => s.trim().split('@')).filter(x => x[0]), usualSpots = [[], ['middle'], ['left', 'right'], ['left', 'middle', 'right']][list.length] ?? [];
    view.cast = list.map(x => x[0]); view.spots = Object.fromEntries(list.map(([who, spot], i) => [who, spot ?? usualSpots[i]]));
  }
  for (const [k, v] of tags) if (k === 'mood') { const [who, m] = v.split('='); view.moods[who] = m; }
  if (has('put')) view.put = [...new Set([...view.put, has('put')])];
  if (has('day')) view.day = +has('day'); if (has('money')) view.money = true;
  if (has('phone')) view.phone = true; if (has('phoneoff')) view.phone = false;
}
export const commas = s => String(s).replace(/(?<![\d.])\d{4,}(?![\d.]*\.\d)/g, n => (+n).toLocaleString('en-US')); // 1500 in the story shows as 1,500
export const spotAt = { left: 27, middle: 50, right: 73 }; // % of the stage
export function layersOf(view, pictures) { // pictures and people to draw: a string, or { who, pic, spot }
  const plan = [...(places[view.bg] ?? ['places/' + view.bg, '@', ...(pictures.includes(`places/${view.bg}-front`) ? [`places/${view.bg}-front`] : [])])];
  const rest = view.cast.filter(w => !plan.includes('@' + w) && !plan.includes(`@${w}-bed`)); // people without a spot of their own here
  if (!plan.includes('@')) { const front = plan.findIndex(l => l.endsWith('-front')); plan.splice(front < 0 ? plan.length : front, 0, '@'); }
  const person = (pic, spot) => ({ who: pic.replace('-bed', ''), pic, spot });
  return plan.filter(l => !view.hide.includes(l)).flatMap(l => l === '@' ? rest.map(w => person(w, view.spots[w])) : l[0] === '@' ? person(l.slice(1), null) : l).filter(l => !l.who || view.cast.includes(l.who));
}
