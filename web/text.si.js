// Every Sinhala word on the screens that is not in the story file. Another language is another file like this one.
export const names = {
  UNKNOWN: 'නොදන්න නම්බරයක්', YOU: 'ඔයා', AMMA: 'අම්මා', THATHTHA: 'තාත්තා', SHEHAN: 'ෂෙහාන්', SIRIPALA: 'සිරිපාල මාමා',
  THARSHINI: 'තර්ෂිණී', NANGI: 'නංගි', NIZAM: 'නිසාම් මාමා', PERERA: 'පෙරේරා නෝනා', VANMAN: 'වෑන් එකේ කෙනා', // FRIEND shows the name the player typed
};
export const t = {
  game: 'රුපියල් දාහේ කතාව', who: 'ඔයා කවුද?', boy: 'මල්ලි', girl: 'නංගි', start: 'පටන් ගමු', namesTitle: 'කතාව ඔයාගේ කරගමු', namesNote: 'මේ නම් තියෙන්නේ මේ ෆෝන් එකේ විතරයි.', eg: n => 'උදා: ' + n, namesGo: 'කතාවට යමු', resume: 'නැවතුණු තැනින් යමු', next: 'ඊළඟට',
  rs: n => 'රු. ' + n.toLocaleString('en-US'), day: n => n + ' වෙනි දවස', goal: 'ඕනේ',
  openDrawer: 'ලාච්චුව අරින්න', openEnvelope: 'කවරය අරින්න',
  ok: 'මේක තෝරනවා', calc: 'ගණකය', close: 'වහන්න', now: 'දැන්',
  endTitle: 'පළවෙනි පරිච්ඡේදය ඉවරයි', left: 'ටින් එකේ', needed: 'තාත්තාට ඕනේ', undo: 'තීරණේ වෙනස් කරන්න', undoNote: 'පුළුවන් එක පාරයි', sums: 'ගාණ බලමු', again: 'මුල ඉඳන්', more: 'මතු සම්බන්ධයි',
  yours: 'ඔයා ගත්තේ', best: 'හොඳම එක', soon: 'දෙවෙනි පරිච්ඡේදය ළඟදීම!',
};
// The names a player can type, in the order they are asked. key is the VAR in the story file. The hint shows in grey, and is used if the box is left empty.
export const asks = [
  { key: 'player', label: 'ඔයාගේ නම', hint: { boy: 'කසුන්', girl: 'සඳුනි' } },
  { key: 'friend', label: 'යාළුවාගේ නම', hint: 'ෆාසිල්' },
  { key: 'village', label: 'ගම / නගරය', hint: 'කොලොන්ගොල්ල' },
];
