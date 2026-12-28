=== vesak ===
// Vesak night. Suddenly the power goes.
වෙසක් රෑ. එකපාරටම ලයිට් යනවා. #bg:lane #night #cast: #day:10 #title:වෙසක් රෑ
// Then the whole temple road lights up at once. Your lanterns, turning slowly in the wind.
ඊළඟට මුළු පන්සල් පාරම එකපාර එළිය වෙනවා. ඔයාගේ කූඩු හුළඟට හෙමින් කැරකෙනවා. #bg:lane #cast:
// Shehan is there. He holds up his phone and takes a photo of your lantern.
ෂෙහානුත් එතන. ෆෝන් එක උස්සලා ඔයාගේ කූඩුවක ෆොටෝ එකක් ගන්නවා. #cast:shehan
// He doesn't say anything. He just nods.
එයා මුකුත් කියන්නේ නෑ. ඔළුව විතරක් වනනවා.
{
- cash >= 4500: -> key
- cash >= 3300: -> longbook
- else: -> emptyyard
}
