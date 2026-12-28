// Starts a new scene: npm run scene bamboo
const fs = require('fs'), path = require('path'), at = (...p) => path.join(__dirname, '../story', ...p), name = process.argv[2];
if (!/^[a-z]+$/.test(name ?? '')) { console.error('Give the scene one short English word: npm run scene bamboo'); process.exit(1); }
const old = fs.readdirSync(at('scenes')).filter(f => f.endsWith('.ink')).sort(); if (old.some(f => f.slice(3) === name + '.ink')) { console.error('There is already a scene called ' + name); process.exit(1); }
const file = `${String(old.length + 1).padStart(2, '0')}-${name}.ink`;
fs.writeFileSync(at('scenes', file), `=== ${name} ===
// The English meaning goes above each line.
මෙතනින් පටන් ගන්න. #bg:shop #cast:siripala,shehan #day:2 #title:නම
// Which one?
මොකක්ද තෝරන්නේ? #toy:cards #answers:ගාණ
+ [පළවෙනි එක #sub:විස්තරේ #big:100 #pt:2 #key:${name}A #work:50 + 50 = 100 #result:100]
    // What happens
    හරි.
+ [දෙවෙනි එක #sub:විස්තරේ #big:90 #pt:0 #key:${name}B #work:50 + 40 = 90 #result:90]
    // What happens
    හරි.
- -> END
`);
const main = at('chapter1.ink'), s = fs.readFileSync(main, 'utf8'), last = s.lastIndexOf('INCLUDE '), end = s.indexOf('\n', last) + 1;
fs.writeFileSync(main, s.slice(0, end) + `INCLUDE scenes/${file}\n` + s.slice(end));
console.log(`Made story/scenes/${file}. Now change "-> END" in story/scenes/${old.at(-1)} to "-> ${name}".`);
