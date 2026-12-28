// පළවෙනි පරිච්ඡේදය: වෙසක් එකට දවස් දහයයි. (Chapter 1: Ten days to Vesak)
// This file holds the opening and the bookshop. Every word the player reads in the story is here.
//
// One line = one tap in the game. "NAME: words" is speech (names are listed in web/text.si.js), anything else is narration.
// The English meaning is in the comment above each line.
//
// Tags on a line:   #bg:place  #cast:who,who  #mood:who=face  #day:1  #title:words  #money  #phone / #phoneoff  #photo  #toy:name  #show:goods being talked about  #put:goods now on the counter
// Tags on a choice: #sub:small print  #art:picture  #pt:hidden score 0-2  #key:name for the answer page

// Names the player can change on the first screen. {player}, {friend} and {village} put them in a line.
// Never join a Sinhala ending to a name (not {player}ගේ or {village}ේ), because it goes wrong with other names. Use a separate word
// after it, such as "{village} පැත්තේ", or a comma.
VAR player = "කසුන්"
VAR friend = "ෆාසිල්"
VAR village = "කොලොන්ගොල්ල"
VAR cash = 1000
VAR lanterns = 0
VAR score = 0

-> opening

=== opening ===
// It is 11.40 at night. You are under the bedsheet, playing a game on your phone. One life left.
රෑ 11.40යි. ඔයා බෙඩ්ෂීට් එක අස්සේ ෆෝන් එකෙන් ගේම් එකක් ගහනවා. තව එක ලයිෆ් එකයි ඉතුරු. #bg:bedroom #cast:you
// Suddenly a message arrives.
එකපාරටම මැසේජ් එකක් එනවා. #mood:you=surprised #buzz
// <player>, don't block me. This is you. Fifteen years from now.
UNKNOWN: {player}, මාව බ්ලොක් කරන්න එපා. මේ ඔයාමයි. අවුරුදු පහළොවකට පස්සේ. #phone
// I'm sending a photo of our future. It's blurry, because you haven't decided it yet.
UNKNOWN: අපේ අනාගතේ ෆොටෝ එකක් එවනවා. ඒක බොඳයි. ඔයා තාම ඒක තීරණය කරලා නෑනේ. #photo
// Someone is standing in front of a building. You can't see the face. A shop? A campus? A house? You can't tell.
කවුදෝ බිල්ඩිමක් ඉස්සරහ හිටගෙන ඉන්නවා. මූණ පේන්නේ නෑ. කඩයක්ද, කැම්පස් එකක්ද, ගෙයක්ද? කියන්න බෑ.
// <friend>, is this you? Nice try!
YOU: {friend}, මේ ඔයා නේද? හොඳ ට්‍රයි එකක්! #phoneoff #mood:you=grin
// <friend> is asleep. Go to the kitchen. Quietly.
UNKNOWN: {friend} නිදි. කුස්සියට යන්න. හෙමින්. #phone
// Thaththa is sitting with a letter in his hand. Amma counts the money. Then she counts it again.
තාත්තා ලියුමක් අතේ තියාගෙන ඉන්නවා. අම්මා සල්ලි ගණන් කරනවා. ආයෙත් මුල ඉඳන් ගණන් කරනවා. #phoneoff #bg:kitchen #cast:amma,thaththa #mood:thaththa=worried
// We are still Rs. 4,500 short.
AMMA: තව රු. 4,500ක් අඩුයි.
// The instalment is due the morning after Vesak. If we miss this one too, they take the three-wheeler.
THATHTHA: වාරිකේ ගෙවන්න ඕනේ වෙසක් එකට පහුවදා උදේ. මේ පාරත් බැරි වුණොත්, ත්‍රීවීල් එක අරන් යනවා.
// Without it, how do I go on hires? How do we live?
THATHTHA: ඒක නැති වුණොත් මම හයර් යන්නේ කොහොමද? අපි ජීවත් වෙන්නේ කොහොමද?
// You come back to your room. There is something in this drawer.
ඔයා ආපහු කාමරේට එනවා. මේ ලාච්චුවේ මොනවා හරි තියෙන්න ඕනේ. #bg:drawer #cast: #toy:drawer
// The money Achchi gave you for New Year: Rs. 1,000. Vesak is in ten days.
අවුරුද්දට ආච්චි දීපු සල්ලි. රු. 1,000යි. වෙසක් එකට තව දවස් දහයයි. #money
// Our story starts from that envelope.
UNKNOWN: අපේ කතාව පටන් ගන්නේ ඔය කවරෙන්. #phone
-> envelope

=== envelope ===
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
තුනෙන් මොකක්ද ගන්නේ? #toy:packs
// Two small packs. One is Rs. 360 / one pack makes 4 lanterns
+ [පොඩි පැකට් 2ක් #sub:එකක් රු. 360යි. එකකින් කූඩු 4ක් හදන්න පුළුවන්. #art:pack #pt:1 #key:small]
    ~ cash -= 720
    ~ lanterns = 8
    ~ score += 1
    // <player>, people who are scared buy small packs. But you came. That's something.
    SIRIPALA: {player}, පොඩි පැකට් ගන්නේ බය මිනිස්සු. ඒත් ඔයා ආවනේ. ඒකත් ලොකු දෙයක්. #mood:shehan=sad
// One big pack. Rs. 800 / makes 10 lanterns
+ [ලොකු පැකට් 1ක් #sub:රු. 800යි. කූඩු 10ක් හදන්න පුළුවන්. #art:bigpack #pt:2 #key:big]
    ~ cash -= 800
    ~ lanterns = 10
    ~ score += 2
    // <player>, you looked at the lantern, not at the pack.
    SIRIPALA: {player}, ඔයා බැලුවේ පැකට් එක දිහා නෙවෙයි. කූඩුව දිහා. #mood:siripala=happy #mood:shehan=sad
    // Siripala Mama puts a roll of thread in your bag, for free.
    සිරිපාල මාමා නූල් රෝලකුත් නිකම්ම ඔයාගේ බෑග් එකට දානවා. #mood:siripala=happy
// Eight plastic lanterns. One is Rs. 150 / 20% off that
+ [ප්ලාස්ටික් කූඩු 8ක් #sub:එකක් රු. 150යි. ඒකෙන් 20%ක් අඩුයි. #art:plastic #pt:0 #key:plastic]
    ~ cash -= 960
    ~ lanterns = 8
    // Shehan counts the money twice, laughing.
    ෂෙහාන් හිනා වෙවී සල්ලි දෙපාරක් ගණන් කරනවා. #mood:shehan=grin
    // You look in your pocket. There is only enough left for the bus.
    ඔයා සාක්කුව බලනවා. බස් එකට යන්න විතරයි ඉතුරු. #mood:shehan=grin
- // Good, <player>. The first decision is made. It can't be deleted from the photo now.
UNKNOWN: හොඳයි, {player}. පළවෙනි තීරණේ ගත්තා. දැන් ඒක ෆොටෝ එකෙන් මකන්න බෑ. #phone
-> END
