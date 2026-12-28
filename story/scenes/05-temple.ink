=== temple ===
// Mrs. Perera has come to the bookshop. The temple road needs 20 lanterns.
පෙරේරා නෝනා පොත් කඩේට ඇවිත්. පන්සල් පාරට කූඩු 20ක් ඕනේ. #phoneoff #bg:shop #cast:perera@right,shehan #day:4 #title:ලොකු ඩිස්කවුන්ට් එක
// The one with the lower price gets the order. Shehan, you first.
PERERA: අඩු මිලට දෙන කෙනාට ඕඩර් එක දෙනවා. ෂෙහාන්, ඔයා ඉස්සෙල්ලා කියන්න.
// The usual price is Rs. 400. That's 20% off!
SHEHAN: සාමාන්‍ය මිල රු. 400යි. ඒකෙන් 20%ක් අඩුයි! #mood:shehan=grin
// And because it's for the temple, another 10% off the new price!
SHEHAN: පන්සලට නිසා, ඒ අඩු කරපු මිලෙනුත් තව 10%ක් අඩුයි! #mood:shehan=grin
// So that's 30% off, no? Very good.
PERERA: එතකොට 30%ක් අඩුයි නේද? හරිම හොඳයි.
// And what is your price, child?
PERERA: දරුවෝ, ඔයාගේ මිල කීයද?
// Listen! With the bulb, one lantern costs Rs. 190 to make. Don't forget that.
FRIEND: අහන්න! බල්බ් එකත් එක්ක කූඩුවක් හදන්න රු. 190ක් යනවා. ඒක අමතක කරන්න එපා.
// Say more than Shehan and you may lose the order. Say much less and your profit shrinks.
ෂෙහාන්ට වඩා වැඩියෙන් කිව්වොත් ඕඩර් එක නැති වෙන්න පුළුවන්. ගොඩක් අඩුවෙන් කිව්වොත් ලාබේ අඩු වෙනවා.
// What price do you say for one lantern?
එක කූඩුවකට කීයක් කියනවද? #toy:cards #answers:ඕඩර් එකෙන් ලාබේ කීයද? #bestword:වැඩිම ලාබේ
// Rs. 275 / Rs. 85 profit from one lantern
+ [රු. 275 #sub:එක කූඩුවකින් ලාබේ රු. 85යි. #big:රු. 275 #pt:1 #key:p275 #work:275 − 190 = 85; 85 × 20 = 1700 #result:1700 #unit:රුපියල් ලාබ]
    ~ order = 20
    ~ price = 275
    ~ score += 1
    // Good! All 20 are yours.
    PERERA: හරි! කූඩු 20ම ඔයාට. #mood:perera=happy
    // She said it very quickly.
    එයා ඒක කිව්වේ හරිම ඉක්මනට. #mood:perera=happy
    // I worked out Shehan's real price. It's Rs. 288. You could have said a little more.
    THARSHINI: මම ෂෙහාන්ගේ ඇත්තම මිල හදලා බැලුවා. රු. 288යි. ඔයාට තව ටිකක් වැඩියෙන් කියන්න තිබුණා. #cast:tharshini
// Rs. 285 / Rs. 95 profit from one lantern
+ [රු. 285 #sub:එක කූඩුවකින් ලාබේ රු. 95යි. #big:රු. 285 #pt:2 #key:p285 #work:400 × 20% = 80; 400 − 80 = 320; 320 × 10% = 32; 320 − 32 = 288; 285 − 190 = 95; 95 × 20 = 1900 #result:1900 #unit:රුපියල් ලාබ]
    ~ order = 20
    ~ price = 285
    ~ score += 2
    // But Shehan's is 280, no?
    PERERA: ඒත් ෂෙහාන්ගේ එක රු. 280යි නේද?
    // Please check it once more, madam.
    YOU: ආයෙත් එක පාරක් බලන්න, නෝනා.
    // She taps the calculator. Then taps it again. She looks at Shehan for a long time.
    එයා ගණකය ඔබනවා. ආයෙත් ඔබනවා. ෂෙහාන් දිහා ටික වෙලාවක් බලන් ඉන්නවා. #mood:shehan=sad
    // Rs. 288! All 20 lanterns are yours, child.
    PERERA: රු. 288යි! දරුවෝ, කූඩු 20ම ඔයාට. #mood:perera=happy #mood:shehan=sad
// Rs. 290 / Rs. 100 profit from one lantern
+ [රු. 290 #sub:එක කූඩුවකින් ලාබේ රු. 100යි. #big:රු. 290 #pt:0 #key:p290 #work:290 − 288 = 2; 290 − 190 = 100; 100 × 10 = 1000 #result:1000 #unit:රුපියල් ලාබ]
    ~ order = 10
    ~ price = 290
    // Mrs. Perera works out both prices. Shehan's is lower. By just two rupees.
    පෙරේරා නෝනා මිල දෙකම හදලා බලනවා. ෂෙහාන්ගේ එක අඩුයි. රුපියල් දෙකකින් විතරයි.
    // Two rupees is nothing. Make ten each, both of you.
    PERERA: රුපියල් දෙකක් මොකක්ද? දෙන්නාම කූඩු 10 ගානේ හදන්න.
- // Your order: <n> lanterns. Rs. <price> each.
ඔයාගේ ඕඩර් එක: කූඩු {order}යි. එකක් රු. {price}යි.
-> borrow
