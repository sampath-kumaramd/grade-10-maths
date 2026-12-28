// Every Sinhala word on the screens that is not in the story file. Another language is another file like this one.
export const names = {
  UNKNOWN: 'නොදන්න නම්බරයක්', YOU: 'ඔයා', AMMA: 'අම්මා', THATHTHA: 'තාත්තා', SHEHAN: 'ෂෙහාන්', SIRIPALA: 'සිරිපාල මාමා',
};
export const t = {
  game: 'රුපියල් දාහේ කතාව', who: 'ඔයා කවුද?', boy: 'මල්ලි', girl: 'නංගි', start: 'පටන් ගමු', namesTitle: 'කතාව ඔයාගේ කරගමු', namesNote: 'මේ නම් තියෙන්නේ මේ ෆෝන් එකේ විතරයි.', namesGo: 'කතාවට යමු', resume: 'නැවතුණු තැනින් යමු', next: 'ඊළඟට',
  rs: n => 'රු. ' + n.toLocaleString('en-US'), day: n => n + ' වෙනි දවස', goal: 'ඕනේ',
  openDrawer: 'ලාච්චුව අරින්න', openEnvelope: 'කවරය අරින්න',
  buy: 'මේක ගන්නවා', calc: 'ගණකය', close: 'වහන්න', now: 'දැන්',
  endTitle: 'පළවෙනි දවස ඉවරයි', lanterns: 'කූඩු', left: 'ඉතුරු සල්ලි', undo: 'තීරණේ වෙනස් කරන්න', undoNote: 'පුළුවන් එක පාරයි', sums: 'ගාණ බලමු', again: 'මුල ඉඳන්', more: 'මතු සම්බන්ධයි',
  sumsTitle: 'එක කූඩුවකට කීයක් ගියාද?', yours: 'ඔයා ගත්තේ', best: 'අඩුම වියදම', per: 'කූඩුවකට', soon: 'දෙවෙනි තීරණේ ළඟදීම!',
};
// The names a player can change, in the order they are asked. key is the VAR in the story file. The first pick is used if the box is left empty.
export const asks = [
  { key: 'player', label: 'ඔයාගේ නම', picks: { boy: ['කසුන්', 'අෂ්ෆාක්', 'කවින්'], girl: ['සඳුනි', 'ෆාතිමා', 'කාව්‍යා'] } },
  { key: 'friend', label: 'යාළුවාගේ නම', picks: ['ෆාසිල්', 'දිනුක', 'නෙත්මි'] },
  { key: 'village', label: 'ගම / නගරය', picks: ['කොලොන්ගොල්ල', 'මාතර', 'යාපනය'] },
];
// The answer page: the working for each choice in the bookshop.
export const sums = [
  { key: 'small', art: 'pack', name: 'පොඩි පැකට් 2ක්', lines: ['2 × 360 = 720', '2 × 4 = 8', '720 ÷ 8 = 90'], per: 90 },
  { key: 'big', art: 'bigpack', name: 'ලොකු පැකට් 1ක්', lines: ['800 ÷ 10 = 80'], per: 80 },
  { key: 'plastic', art: 'plastic', name: 'ප්ලාස්ටික් කූඩු 8ක්', lines: ['150 × 20% = 30', '150 − 30 = 120'], per: 120 },
];
