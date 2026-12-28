// Lists the pictures the story uses that are not in web/art yet.
const fs = require('fs'), { web } = require('./walk.js');
const need = JSON.parse(fs.readFileSync(web('chapters/pictures.json'))).filter(p => !fs.existsSync(web(`art/${p}.webp`)));
const kind = p => p.startsWith('people/') ? 'person, see-through background, head to feet' : p.endsWith('-front') ? 'front part of a place, see-through background' : p.startsWith('places/') ? 'place, tall 9:16, no see-through parts' : p === 'things/wheeler' ? 'the three-wheeler in the yard, see-through background' : 'one thing, see-through background';
console.log(need.length ? need.map(p => `${p.split('/')[1]}.png   ${kind(p)}`).join('\n') : 'Every picture is there.');
