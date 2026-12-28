=== bamboo ===
// The evening of day two. Tharshini is in your front yard.
දෙවෙනි දවස හවස. තර්ෂිණී ඔයාගේ ගෙදර මිදුලේ. #bg:yard #cast:tharshini #day:2 #title:පොරොන්දුව
{cash == 40:
    // Tharshini picks up a plastic lantern and looks at it. She says nothing.
    තර්ෂිණී ප්ලාස්ටික් කූඩුවක් අතට අරන් බලනවා. මුකුත් කියන්නේ නෑ.
- else:
    // Tharshini ties lanterns the way she bowls. Fast. Straight.
    තර්ෂිණී කූඩු බඳින්නේ බෝල් දානවා වගේ. වේගෙන්. කෙළින්ම.
}
// I'll give you both Rs. 50 for every hour you help. Promise.
YOU: උදව් කරන හැම පැයකටම රු. 50 ගානේ දෙන්නාටම දෙනවා. පොරොන්දුයි.
// Okay. I don't forget promises.
THARSHINI: හරි. මට පොරොන්දු අමතක වෙන්නේ නෑ.
// The other person is <friend>. Late, as always. Suddenly, a call.
අනිත් කෙනා {friend}. හැමදාම වගේ පරක්කුයි. එකපාරටම කෝල් එකක් එනවා. #buzz
// <player>! Uncle Nizam at the hotel wants lanterns for tomorrow. Rs. 200 each!
FRIEND: {player}! හෝටලේ නිසාම් මාමාට හෙටට කූඩු ඕනෙලු. එකක් රු. 200යි!
// He's on the line now. Talk!
FRIEND: එයා දැන් ලයින් එකේ ඉන්නවා. කතා කරන්න!
// Hello! How many can you give me? Tell me exactly. I'll tell my guests that number.
NIZAM: හලෝ! කූඩු කීයක් දෙන්න පුළුවන්ද? හරියටම කියන්න. මම අමුත්තන්ට කියන්නේ ඒ ගාණ.
// Behind the house there are 8 strips of bamboo left from the fence. Each one is 3.5 metres. Free!
ගේ පිටිපස්සේ වැටෙන් ඉතුරු වුණු උණ පතුරු 8ක් තියෙනවා. එකක් මීටර් 3.5යි. ඒවා හම්බෙන්නේ නිකම්ම! #show:bamboo
// Wait, look before you say it. One lantern needs 6 squares. One square needs 4 sticks. One stick is 25 centimetres.
THARSHINI: ඉන්න, කියන්න කලින් බලමු. එක කූඩුවකට කොටු 6ක් ඕනේ. එක කොටුවකට කෝටු 4යි. කෝටුවක් සෙන්ටිමීටර් 25යි. #show:bamboo
// Say too many and you break a promise. Say too few and you lose money.
THARSHINI: වැඩියෙන් කිව්වොත් පොරොන්දුව කැඩෙනවා. අඩුවෙන් කිව්වොත් සල්ලි අඩු වෙනවා.
// How many lanterns do you promise Uncle Nizam?
නිසාම් මාමාට කූඩු කීයක් පොරොන්දු වෙනවද? #toy:cards #answers:උණ පතුරු 8න් කූඩු කීයද? #bestword:හරියටම ගැළපෙනවා
// 3 lanterns / If you give 3, Rs. 600
+ [කූඩු 3ක් #sub:තුනක් දුන්නොත් රු. 600යි. #big:3 #pt:1 #key:three #work:350 ÷ 25 = 14; 8 × 14 = 112; 6 × 4 = 24; 3 × 24 = 72; 112 − 72 = 40 #result:40 #unit:ඉතුරු කෝටු]
    ~ cash += 600
    ~ score += 1
    // You make three and give them. Uncle Nizam is happy.
    කූඩු තුනක් හදලා දෙනවා. නිසාම් මාමාට සතුටුයි.
    // Tharshini looks at the pile of sticks left over.
    තර්ෂිණී ඉතුරු කෝටු ගොඩ දිහා බලනවා.
    // There was another one in there.
    THARSHINI: ඔතන තව කූඩුවක් තිබුණා.
// 4 lanterns / If you give 4, Rs. 800
+ [කූඩු 4ක් #sub:හතරක් දුන්නොත් රු. 800යි. #big:4 #pt:2 #key:four #work:350 ÷ 25 = 14; 8 × 14 = 112; 6 × 4 = 24; 4 × 24 = 96; 112 − 96 = 16 #result:16 #unit:ඉතුරු කෝටු]
    ~ cash += 800
    ~ score += 2
    // Four lanterns. Sixteen sticks left over. Not enough for one more.
    කූඩු හතරයි. කෝටු 16ක් ඉතුරුයි. තව එකකට මදි.
    // You gave me exactly what you said! Take these rolls home.
    NIZAM: කිව්ව ගාණටම දුන්නා! මේ රෝල්ස් ටික ගෙදරට අරන් යන්න.
    // Nangi eats three rolls. On her own.
    නංගි රෝල්ස් තුනක් කනවා. තනියම. #cast:nangi #mood:nangi=happy
// 5 lanterns / If you give 5, Rs. 1,000
+ [කූඩු 5ක් #sub:පහක් දුන්නොත් රු. 1,000යි. #big:5 #pt:0 #key:five #work:350 ÷ 25 = 14; 8 × 14 = 112; 6 × 4 = 24; 5 × 24 = 120; 120 − 112 = 8 #result:8 #unit:මදි කෝටු]
    // Midnight. Four lanterns are done. There aren't enough sticks for the fifth.
    රෑ දොළහයි. කූඩු හතරක් ඉවරයි. පස්වෙනි එකට කෝටු මදි. #bg:yard #night #cast:you #mood:you=worried
    // I told my guests five. I have to take off Rs. 100.
    NIZAM: මම අමුත්තන්ට කිව්වේ පහක් කියලා. රු. 100ක් අඩු කරන්න වෙනවා.
    ~ cash += 700
    // He doesn't shout. That feels worse.
    එයා කෑගහන්නේ නෑ. ඒක තමයි වැඩියෙන්ම දුක.
- // The tin now has Rs. <cash>.
ටින් එකේ දැන් රු. {cash}ක් තියෙනවා.
-> junction
