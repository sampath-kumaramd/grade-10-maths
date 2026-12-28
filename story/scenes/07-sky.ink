=== sky ===
// Tomorrow is Vesak. Amma has made a big pot of spicy kadala.
හෙට වෙසක්. අම්මා ලොකු වළඳක් පිරෙන්න කඩල හදලා. #bg:kitchen #cast:amma #mood:amma=happy #day:9 #title:වැස්ස
// Tonight the whole village is out to see the lanterns. We can sell these.
AMMA: අද රෑ ගමම කූඩු බලන්න එනවා. මේවා විකුණන්න පුළුවන්. #mood:amma=happy
// On the radio: 60% chance of heavy rain tonight.
රේඩියෝ එකෙන් කියනවා: අද රෑ තද වැස්සක් එන්න ඉඩ 60%යි. #mood:amma=worried
// Let's go to the lake! There's no roof. But everyone is there!
FRIEND: වැව ළඟට යමු! වහලක් නෑ. ඒත් ඔක්කොම මිනිස්සු එතන!
// Come to my hotel veranda. Fewer people. But there is a roof.
NIZAM: මගේ හෝටලේ ඉස්තෝප්පුවට එන්න. සෙනඟ අඩුයි. ඒත් වහලක් තියෙනවා.
// Or we can stay home and eat it ourselves.
AMMA: නැත්නම් ගෙදර ඉඳන් අපිම කමු. #mood:amma=happy
// Where do you take the kadala?
කඩල ටික කොහෙටද අරන් යන්නේ? #toy:cards #answers:මේ වගේ දවස් 10ක් ආවොත් කීයද? #bestword:වැඩිම සල්ලි
// By the lake / No rain: Rs. 1,500. Rain: Rs. 0.
+ [වැව ළඟට #sub:වැස්සේ නැත්නම් රු. 1,500යි. වැස්සොත් රු. 0යි. #art:lake #pt:1 #key:lake #work:10 × 40% = 4; 4 × 1500 = 6000 #result:6000 #unit:රුපියල්, දවස් 10කට]
    ~ score += 1
    {rain:
        // The first drop falls in the kadala. Then all the others.
        පළවෙනි වැහි බින්දුව වැටෙන්නේ කඩල උඩට. ඊට පස්සේ අනිත් ඔක්කොම. #bg:lake #rain #cast:you #mood:you=worried
        // You run with the pot on your head. You want to laugh and cry.
        වළඳ ඔළුවේ තියාගෙන දුවනවා. හිනාත් යනවා, ඇඬෙනවත් එක්ක.
    - else:
        ~ cash += 1500
        // The sky is full of stars. The lake is full of lights. The queue never ends.
        අහස පුරා තරු. වැව පුරා එළි. පෝලිම ඉවර වෙන්නේම නෑ. #bg:lake #cast:you #mood:you=happy
        // It's finished! Even the pot is empty!
        FRIEND: ඉවරයි! වළඳත් හිස්!
    }
// Uncle Nizam's veranda / Rain or no rain, Rs. 700
+ [හෝටලේ ඉස්තෝප්පුවට #sub:වැස්සත් නැතත් රු. 700යි. #art:veranda #pt:2 #key:veranda #work:10 × 700 = 7000 #result:7000 #unit:රුපියල්, දවස් 10කට]
    ~ cash += 700
    ~ score += 2
    {rain:
        // Heavy rain! Everyone runs to the nearest roof. Your roof.
        තද වැස්සක්! ඔක්කොම ළඟම තියෙන වහලක් යටට දුවනවා. ඔයාගේ වහල යටට. #bg:veranda #rain #cast:nizam
        // Didn't I tell you? There's a roof!
        NIZAM: මම කිව්වේ නැද්ද? වහලක් තියෙනවා කියලා!
    - else:
        // No rain. You can hear the crowd at the lake from here.
        වැස්සක් නෑ. වැව ළඟ සෙනඟගේ සද්දේ මෙහෙටත් ඇහෙනවා. #bg:veranda #cast:nizam
        // Still, the tin gets a little heavier.
        ඒත් ටින් එක ටිකක් බර වෙනවා.
    }
// Stay home / Rs. 0, but you eat kadala
+ [ගෙදර ඉන්නවා #sub:රු. 0යි. ඒත් කඩල කන්න පුළුවන්. #art:kadala #pt:0 #key:home #work:10 × 0 = 0 #result:0 #unit:රුපියල්, දවස් 10කට]
    {rain:
        // Rain on the roof. Hot kadala. Everyone at home, in one place.
        වහලට වැස්ස. උණු උණු කඩල. ගෙදර ඔක්කොම එකම තැන. #bg:kitchen #rain #cast:amma #mood:amma=happy
    - else:
        // No rain. Nangi eats until she can't move.
        වැස්සක් නෑ. නංගි හෙල්ලෙන්න බැරි වෙනකන් කඩල කනවා. #bg:yard #night #cast:nangi #mood:nangi=sleepy
    }
    // The money in the tin stays the same.
    ටින් එකේ සල්ලි එහෙමමයි.
- // The tin has Rs. <cash>.
ටින් එකේ රු. {cash}ක් තියෙනවා.
-> promise
