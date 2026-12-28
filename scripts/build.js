// Turns every story/*.ink file into web/chapters/*.json and copies the story engine and fonts. Stops on a story mistake.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { Compiler, CompilerOptions } = require('inkjs/full');
const root = path.join(__dirname, '..'), at = (...p) => path.join(root, ...p);
let bad = 0;
for (const d of ['chapters', 'vendor', 'fonts']) fs.mkdirSync(at('web', d), { recursive: true });
for (const f of fs.readdirSync(at('story')).filter(f => f.endsWith('.ink'))) {
  const say = (msg, type) => { console.error(f, msg); if (type !== 0) bad = 1; };
  try {
    const story = JSON.parse(new Compiler(fs.readFileSync(at('story', f), 'utf8'), new CompilerOptions(null, [], false, say)).Compile().ToJson());
    const version = crypto.createHash('sha1').update(JSON.stringify(story)).digest('hex').slice(0, 10); // an old save is dropped when the story changes
    fs.writeFileSync(at('web/chapters', f.replace('.ink', '.json')), JSON.stringify({ version, story }));
    console.log('built', f);
  } catch (e) { console.error(f, e.message); bad = 1; }
}
fs.copyFileSync(at('node_modules/inkjs/dist/ink.js'), at('web/vendor/ink.js'));
let css = '';
for (const [pkg, weights] of [['noto-sans-sinhala', [600, 700]], ['gemunu-libre', [700]]]) for (const w of weights) {
  css += fs.readFileSync(at('node_modules/@fontsource', pkg, w + '.css'), 'utf8').replace(/@font-face\s*{[^}]*}/g, rule => {
    if (!/-(sinhala|latin)-\d+-normal/.test(rule)) return '';
    const file = rule.match(/files\/([^)]+\.woff2)/)[1]; fs.copyFileSync(at('node_modules/@fontsource', pkg, 'files', file), at('web/fonts', file));
    return rule.replace(/src:[^;]+;/, `src: url(${file}) format("woff2");`);
  });
  fs.copyFileSync(at('node_modules/@fontsource', pkg, 'LICENSE'), at('web/fonts', pkg + '-LICENSE.txt'));
}
fs.writeFileSync(at('web/fonts/fonts.css'), css);
process.exit(bad);
