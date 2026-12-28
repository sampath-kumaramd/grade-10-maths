=== promise ===
// It is Vesak day. You sit in the yard with the tin.
අද වෙසක්. ඔයා ටින් එකත් එක්ක මිදුලේ ඉන්නවා. #bg:yard #cast:tharshini #day:10 #title:පැය අටක්
// Tharshini worked for 8 hours. <friend>, 4 hours.
තර්ෂිණී පැය 8ක් වැඩ කළා. {friend}, පැය 4යි.
// You promised Rs. 50 for an hour.
ඔයා පොරොන්දු වුණේ පැයකට රු. 50 ගානේ.
// Just split it in half! We're friends, no?
FRIEND: බාගෙට බාගේ බෙදමු! අපි යාළුවෝනේ!
// Tharshini looks towards the road where Thaththa's three-wheeler stands.
තර්ෂිණී තාත්තාගේ ත්‍රීවීල් එක දිහා බලනවා.
// If you need it for the instalment, keep it. I don't mind.
THARSHINI: වාරිකේට ඕනේ නම් තියාගන්න. මට කමක් නෑ.
// What do you do?
ඔයා මොකද කරන්නේ? #toy:cards #answers:පැයකට කීයක් ලැබුණද? #bestword:පොරොන්දු වුණු ගාණ
// By the hours / Tharshini Rs. 400, friend Rs. 200
+ [පැය ගාණට දෙනවා #sub:තර්ෂිණීට රු. 400යි. යාළුවාට රු. 200යි. #big:රු. 400 + 200 #pt:2 #key:hours #work:8 × 50 = 400; 4 × 50 = 200; 400 ÷ 8 = 50; 200 ÷ 4 = 50 #result:50 #unit:රුපියල්, දෙන්නාටම පැයකට]
    ~ cash -= 600
    ~ score += 2
    // Fair. I slept for some of those four hours too.
    FRIEND: සාධාරණයි. ඒ පැය හතරෙනුත් ටිකක් මම නිදි.
    // Tharshini laughs. For the first time in ten days.
    තර්ෂිණී හිනා වෙනවා. දවස් දහයකට පළවෙනි වතාවට. #mood:tharshini=happy
// Half each / Rs. 300 each
+ [බාගෙට බාගේ දෙනවා #sub:එක්කෙනෙකුට රු. 300 ගානේ. #big:රු. 300 + 300 #pt:0 #key:half #work:300 ÷ 8 = 37.5; 300 ÷ 4 = 75 #result:37.5 #unit:රුපියල්, තර්ෂිණීට පැයකට]
    ~ cash -= 600
    // Thank you! You're the best!
    FRIEND: තෑන්ක් යූ! ඔයා නියමයි!
    // Tharshini folds the notes very small.
    තර්ෂිණී සල්ලි කොළ ටික පුංචියට නවනවා. #mood:tharshini=sad
    // Eight hours.
    THARSHINI: පැය අටක්. #mood:tharshini=sad
// Keep it all / pay them another day
+ [ඔක්කොම තියාගන්නවා #sub:දැන් රු. 0යි. දෙන්නාටම පස්සේ දෙනවා. #art:tin #pt:0 #key:keep #work:0 ÷ 8 = 0 #result:0 #unit:රුපියල්, දෙන්නාටම පැයකට]
    ~ owes = true
    // It's okay, they both say.
    කමක් නෑ, දෙන්නාම කියනවා. #mood:tharshini=sad
    // That day they go home earlier than usual.
    එදා දෙන්නාම වෙනදාට කලින් ගෙදර යනවා. #cast:you #mood:you=worried
- // The tin now has Rs. <cash>. Thaththa needs Rs. 4,500.
ටින් එකේ දැන් රු. {cash}ක් තියෙනවා. තාත්තාට ඕනේ රු. 4,500යි.
-> vesak
