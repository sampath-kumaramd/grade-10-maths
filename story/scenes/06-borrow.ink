=== borrow ===
{order == 20:
    // Making 20 lanterns costs Rs. 3,800. You have only Rs. <cash>.
    කූඩු 20ක් හදන්න රු. 3,800ක් යනවා. ඔයා ළඟ තියෙන්නේ රු. {cash}යි. #bg:shop #cast:siripala #title:ණයක් තුන් විදිහකට
    // The temple pays in five days. Until then you need to borrow Rs. 2,000.
    පන්සලෙන් සල්ලි දෙන්නේ තව දවස් 5කින්. එතකන් රු. 2,000ක් ණයට ඕනේ.
- else:
    // You have enough money for the 10 lanterns. But a tyre on Thaththa's three-wheeler has burst.
    කූඩු 10ට ඔයා ළඟ සල්ලි ඇති. ඒත් තාත්තාගේ ත්‍රීවීල් එකේ ටයර් එකක් පුපුරලා. #bg:shop #cast:siripala #title:ණයක් තුන් විදිහකට
    // He needs to borrow Rs. 2,000 for five days. He asks you which one is best.
    එයාට දවස් 5කට රු. 2,000ක් ණයට ඕනේ. කාගෙන්ද ගන්නේ කියලා ඔයාගෙන් අහනවා.
}
// I will lend it. The interest is 5% for the month. Bring it back early, and you still pay the full month.
SIRIPALA: මම දෙන්නම්. මාසෙට පොලිය 5%යි. කලින් ගෙනත් දුන්නත් මාසෙම පොලිය දෙන්න ඕනේ. #mood:siripala=explain
// Five percent? Here, there's a phone app. Zero percent interest!
FRIEND: 5%ක්? මෙන්න ෆෝන් ඇප් එකක්. පොලිය 0%යි!
// Below it, in tiny letters: 15% service charge. Taken off before the money is sent.
ඒකේ යටින් පුංචි අකුරෙන්: සර්විස් චාජ් එක 15%යි. සල්ලි එවන්න කලින් ඒක කපාගන්නවා.
// There is a white van near your gate.
ගේට්ටුව ළඟ සුදු වෑන් එකක්. #bg:yard #cast:vanman
// Only two percent, child. Two percent a day. You won't even feel it.
VANMAN: 2%යි දරුවෝ. දවසකට 2%යි. දැනෙන්නෙවත් නෑ.
// Rs. 2,000. For five days. Who do you borrow from?
රු. 2,000යි. දවස් 5කට. කාගෙන්ද ගන්නේ? #toy:cards #answers:දවස් 5කට ණයට කීයක් යනවද? #bestword:අඩුම වියදම
// Siripala Mama / 5% a month
+ [සිරිපාල මාමා #sub:මාසෙට පොලිය 5%යි. කලින් දුන්නත් මාසෙම පොලිය. #art:longbook #pt:2 #key:book #work:2000 × 5% = 100 #result:100 #unit:රුපියල් පොලිය]
    ~ score += 2
    {order == 20:
        ~ cash += 20 * (price - 190) - 100
    }
    // After five days, Rs. 2,100 goes back.
    දවස් 5කට පස්සේ රු. 2,100ක් ආපහු දෙනවා. #bg:shop #cast:siripala #day:9
    {order == 20:
        // Siripala Mama opens a long book and writes your name in it.
        සිරිපාල මාමා දිග පොතක් ඇරලා ඔයාගේ නම ලියනවා.
    - else:
        // Siripala Mama opens a long book and writes Thaththa's name in it.
        සිරිපාල මාමා දිග පොතක් ඇරලා තාත්තාගේ නම ලියනවා.
    }
    // This page is worth more than the money.
    SIRIPALA: මේ පිටුව සල්ලිවලට වඩා වටිනවා. #mood:siripala=happy
// The phone app / 0% interest, 15% service charge
+ [ෆෝන් ඇප් එක #sub:පොලිය 0%යි. සර්විස් චාජ් එක 15%යි. #art:app #pt:0 #key:app #work:2000 × 15% = 300 #result:300 #unit:රුපියල් චාජ්]
    {order == 20:
        ~ cash += 20 * (price - 190) - 300
    }
    // Only Rs. 1,700 arrives. But Rs. 2,000 has to go back.
    එන්නේ රු. 1,700යි. ඒත් ආපහු දෙන්න ඕනේ රු. 2,000ක්. #bg:yard #cast:you #mood:you=worried #day:9
    // Zero percent. Zero percent of what?
    FRIEND: බිංදුවයි කිව්වනේ. මොකෙන්ද බිංදුව?
// The man in the white van / 2% a day
+ [සුදු වෑන් එකේ කෙනා #sub:දවසකට පොලිය 2%යි. #art:van #pt:1 #key:van #work:2000 × 2% = 40; 40 × 5 = 200 #result:200 #unit:රුපියල් පොලිය]
    ~ score += 1
    {order == 20:
        ~ cash += 20 * (price - 190) - 200
    }
    // Five days later the van is at the gate again. He takes Rs. 2,200.
    දවස් 5කට පස්සේ වෑන් එක ආයෙත් ගේට්ටුව ළඟ. එයා රු. 2,200ක් ගන්නවා. #bg:yard #cast:vanman #day:9
    // Come any time, child. Any time.
    VANMAN: ඕනේ වෙලාවක එන්න දරුවෝ. ඕනේ වෙලාවක.
// Nobody / make only 10 with your own money
+ {order == 20} [කාගෙන්වත් නෑ #sub:තියෙන සල්ලිවලින් කූඩු 10ක් විතරක් හදනවා. #art:tin #pt:1 #key:nobody #work:{price} − 190 = {price - 190}; {price - 190} × 10 = {(price - 190) * 10} #result:{(price - 190) * 10} #unit:රුපියල් ලාබේ අඩුයි]
    ~ score += 1
    ~ cash += 10 * (price - 190)
    // You make only 10 lanterns. Shehan gets the other 10.
    ඔයා හදන්නේ කූඩු 10යි. අනිත් 10 ෂෙහාන්ට. #bg:yard #cast:you #mood:you=worried #day:9
    // But there is no debt. You sleep well.
    ඒත් ණයක් නෑ. රෑට හොඳට නින්ද යනවා. #mood:you=happy
-
{order == 10:
    ~ cash += 1000
    // The temple pays for your 10 lanterns. After the costs, you keep Rs. 1,000.
    පන්සලෙන් ඔයාගේ කූඩු 10ට සල්ලි දෙනවා. වියදම් ඇරලා රු. 1,000ක් ඉතුරුයි. #bg:yard #cast:you #mood:you=happy
}
// Day nine. All the costs are paid. The tin has Rs. <cash>.
නවවෙනි දවස. වියදම් ඔක්කොම ගෙවලා ඉවරයි. ටින් එකේ රු. {cash}ක් තියෙනවා.
-> sky
