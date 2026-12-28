=== bookshop ===
// Every house around <village> hangs a lantern at Vesak. But half of them have no time to make one.
වෙසක් එකට {village} පැත්තේ හැම ගෙදරකම කූඩුවක් එල්ලනවා. ඒත් බාගයකට විතර ඒවා හදන්න වෙලාවක් නෑ. #phoneoff #bg:shop #cast:siripala,shehan #day:1 #title:කවරය
// Before school you run to Siripala Mama's bookshop.
ඉස්කෝලෙ යන්න කලින් ඔයා සිරිපාල මාමගේ පොත් කඩේට දුවනවා.
// Mama, I want to earn money by selling lanterns. What do you have here?
YOU: මාමේ, මට කූඩු විකුණලා සල්ලි හොයන්න ඕනේ. මෙතන මොනවද තියෙන්නේ?
// <player>, you have three choices. Listen carefully.
SIRIPALA: {player}, ඔයාට තෝරන්න දේවල් තුනක් තියෙනවා. හොඳට අහගන්න. #mood:siripala=explain
// One: two small packs. One pack is Rs. 360. You can make 4 lanterns from one. You have to make them yourself.
SIRIPALA: එක: පොඩි පැකට් දෙකක්. පැකට් එකක් රු. 360යි. එකකින් කූඩු 4ක් හදන්න පුළුවන්. හදන්න ඕනේ ඔයාමයි. #show:pack #mood:siripala=explain
// Two: one big pack. Rs. 800. You can make 10 lanterns from it. You have to make these yourself too.
SIRIPALA: දෙක: ලොකු පැකට් එකක්. රු. 800යි. ඒකෙන් කූඩු 10ක් හදන්න පුළුවන්. ඒවත් හදන්න ඕනේ ඔයාමයි. #show:bigpack #mood:siripala=explain
// Making lanterns out of paper? What is this, 1995?
SHEHAN: කඩදාසිවලින් කූඩු හදනවා? මේ මොකක්ද, 1995 ද? #mood:shehan=grin #mood:siripala=neutral
// Three: eight of my plastic lanterns. Already made. You only have to sell them.
SHEHAN: තුන: මගේ ප්ලාස්ටික් කූඩු 8ක්. ඒවා හදලා ඉවරයි. ඔයාට තියෙන්නේ විකුණන්න විතරයි. #show:plastic #mood:shehan=lanterns
// One is Rs. 150. But <player>, twenty percent off, only for you.
SHEHAN: එකක් රු. 150යි. ඒත් {player}, ඔයාට විතරක් 20%ක් අඩුයි. #show:plastic #mood:shehan=lanterns
// Siripala Mama says nothing more. He watches you.
සිරිපාල මාමා තව මුකුත් කියන්නේ නෑ. ඔයා දිහා බලන් ඉන්නවා. #mood:shehan=neutral #put:plastic
// Which one of the three do you take?
තුනෙන් මොකක්ද ගන්නේ? #toy:cards #ok:මේක ගන්නවා #answers:එක කූඩුවකට කීයක් ගියාද? #bestword:අඩුම වියදම
// Two small packs. One is Rs. 360 / one pack makes 4 lanterns
+ [පොඩි පැකට් 2ක් #sub:එකක් රු. 360යි. එකකින් කූඩු 4ක් හදන්න පුළුවන්. #art:pack #pt:1 #key:small #face:shehan=sad #work:2 × 360 = 720; 2 × 4 = 8; 720 ÷ 8 = 90 #result:රු. 90 #unit:කූඩුවකට]
    ~ cash -= 720
    ~ lanterns = 8
    ~ score += 1
    // <player>, people who are scared buy small packs. But you came. That's something.
    SIRIPALA: {player}, පොඩි පැකට් ගන්නේ බය මිනිස්සු. ඒත් ඔයා ආවනේ. ඒකත් ලොකු දෙයක්. #mood:shehan=sad
// One big pack. Rs. 800 / makes 10 lanterns
+ [ලොකු පැකට් 1ක් #sub:රු. 800යි. කූඩු 10ක් හදන්න පුළුවන්. #art:bigpack #pt:2 #key:big #face:shehan=sad #work:800 ÷ 10 = 80 #result:රු. 80 #unit:කූඩුවකට]
    ~ cash -= 800
    ~ lanterns = 10
    ~ score += 2
    // <player>, you looked at the lantern, not at the pack.
    SIRIPALA: {player}, ඔයා බැලුවේ පැකට් එක දිහා නෙවෙයි. කූඩුව දිහා. #mood:siripala=happy #mood:shehan=sad
    // Siripala Mama puts a roll of thread in your bag, for free.
    සිරිපාල මාමා නූල් රෝලකුත් නිකම්ම ඔයාගේ බෑග් එකට දානවා. #mood:siripala=happy
// Eight plastic lanterns. One is Rs. 150 / 20% off that
+ [ප්ලාස්ටික් කූඩු 8ක් #sub:එකක් රු. 150යි. ඒකෙන් 20%ක් අඩුයි. #art:plastic #pt:0 #key:plastic #face:shehan=grin #work:150 × 20% = 30; 150 − 30 = 120 #result:රු. 120 #unit:කූඩුවකට]
    ~ cash -= 960
    ~ lanterns = 8
    // Shehan counts the money twice, laughing.
    ෂෙහාන් හිනා වෙවී සල්ලි දෙපාරක් ගණන් කරනවා. #mood:shehan=grin
    // You look in your pocket. There is only enough left for the bus.
    ඔයා සාක්කුව බලනවා. බස් එකට යන්න විතරයි ඉතුරු. #mood:shehan=grin
- // Good, <player>. The first decision is made. It can't be deleted from the photo now.
UNKNOWN: හොඳයි, {player}. පළවෙනි තීරණේ ගත්තා. දැන් ඒක ෆොටෝ එකෙන් මකන්න බෑ. #phone
-> bamboo
