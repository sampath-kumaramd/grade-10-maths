=== junction ===
// Evening at the junction. Buses, horns, the sound of kottu.
හවස හන්දිය. බස්, හෝන්, කොත්තු ගහන සද්දේ. #bg:junction #cast:tharshini #day:3 #title:මිල ලියන බෝඩ් එක
// You have a table. You have <n> lanterns. But no price board.
මේසයක් තියෙනවා. කූඩු {lanterns}ක් තියෙනවා. ඒත් මිල ලියපු බෝඩ් එකක් නෑ.
// I spent an hour asking people. Listen carefully.
FRIEND: මම පැයක් තිස්සේ මිනිස්සුන්ගෙන් ඇහුවා. හොඳට අහගන්න.
// At Rs. 200, 12 people buy. At Rs. 250, 9 people.
FRIEND: රු. 200 නම් 12 දෙනෙක් ගන්නවා. රු. 250 නම් 9 දෙනෙක්.
// At Rs. 350, only 4 people. And one of them is my aunty.
FRIEND: රු. 350 නම් 4 දෙනයි. ඒකෙනුත් එක්කෙනෙක් මගේ නැන්දා.
// The ones left over, the bus conductor will take for Rs. 100 each.
THARSHINI: ඉතුරු වෙන කූඩු බස් එකේ කොන්දොස්තර එකක් රු. 100ට ගන්නවලු.
// Nangi holds out a blank piece of cardboard.
නංගි හිස් කාඩ්බෝඩ් කෑල්ලක් දික් කරනවා. #cast:nangi #mood:nangi=happy
// How much shall I write?
NANGI: කීයක් කියලද ලියන්නේ? #mood:nangi=happy
// You have <n> lanterns. What price do you write on the board?
කූඩු {lanterns}ක් තියෙනවා. බෝඩ් එකේ ලියන්නේ මොන මිලද? #toy:cards #answers:එදා රෑ කීයක් හම්බ වෙනවද? #bestword:වැඩිම සල්ලි
// Rs. 200 / 12 people will buy
+ [රු. 200 #sub:12 දෙනෙක් ගන්නවා. ඉතුරු ඒවා එකක් රු. 100යි. #art:board #big:රු. 200 #pt:1 #key:p200 #work:{lanterns} × 200 = {lanterns * 200} #result:{lanterns * 200} #unit:රුපියල්]
    ~ board = 200
    ~ cash += 200 * lanterns
    ~ score += 1
    // In forty minutes, everything is sold!
    විනාඩි හතළිහෙන් ඔක්කොම ඉවරයි! #cast:you #mood:you=happy
    // But people are still coming, with money in their hands. The table is empty.
    ඒත් තාම මිනිස්සු එනවා, සල්ලිත් අතේ තියාගෙන. මේසේ හිස්. #mood:you=worried
// Rs. 250 / 9 people will buy
+ [රු. 250 #sub:9 දෙනෙක් ගන්නවා. ඉතුරු ඒවා එකක් රු. 100යි. #art:board #big:රු. 250 #pt:2 #key:p250 #work:{lanterns > 9:9 × 250 = 2250; {lanterns} − 9 = {lanterns - 9}; {lanterns - 9} × 100 = {(lanterns - 9) * 100}; 2250 + {(lanterns - 9) * 100} = {2250 + (lanterns - 9) * 100}|{lanterns} × 250 = {lanterns * 250}} #result:{lanterns > 9:{2250 + (lanterns - 9) * 100}|{lanterns * 250}} #unit:රුපියල්]
    ~ board = 250
    {lanterns > 9:
        ~ cash += 250 * 9 + (lanterns - 9) * 100
    - else:
        ~ cash += 250 * lanterns
    }
    ~ score += 2
    // Slowly. People stop, think, and buy.
    හෙමින් හෙමින්. මිනිස්සු නවතිනවා, හිතනවා, ගන්නවා.
    // At nine, Nangi is asleep. She is still holding the money tin with both hands.
    රෑ නවය වෙද්දී නංගි නිදි. ඒත් සල්ලි ටින් එක අත් දෙකෙන්ම අල්ලගෙන. #cast:nangi #mood:nangi=sleepy
// Rs. 350 / 4 people will buy
+ [රු. 350 #sub:4 දෙනෙක් ගන්නවා. ඉතුරු ඒවා එකක් රු. 100යි. #art:board #big:රු. 350 #pt:1 #key:p350 #work:4 × 350 = 1400; {lanterns} − 4 = {lanterns - 4}; {lanterns - 4} × 100 = {(lanterns - 4) * 100}; 1400 + {(lanterns - 4) * 100} = {1400 + (lanterns - 4) * 100} #result:{1400 + (lanterns - 4) * 100} #unit:රුපියල්]
    ~ board = 350
    ~ cash += 350 * 4 + (lanterns - 4) * 100
    ~ score += 1
    // The aunty buys one and tells the whole junction about it.
    නැන්දා එකක් අරන් හන්දියටම ඒක ගැන කියනවා. #cast:you #mood:you=happy
    // But most people look at the board and walk on. The conductor is the happiest.
    ඒත් ගොඩක් අය බෝඩ් එක බලලා යනවා. වැඩියෙන්ම සතුටු කොන්දොස්තර. #mood:you=worried
- // Now there is Rs. <cash>.
දැන් රු. {cash}ක් තියෙනවා.
// That cardboard is still with me.
UNKNOWN: ඒ කාඩ්බෝඩ් කෑල්ල තාම මං ළඟ තියෙනවා. #phone
-> temple
