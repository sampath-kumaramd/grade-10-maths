# How to add a scene

1. Run `npm run scene bamboo` (one short English word). It makes `story/scenes/NN-bamboo.ink` with an example in it and adds it to `story/chapter1.ink`.
2. In the scene before it, change `-> END` to `-> bamboo`.
3. Write the lines, then run `npm test`. It plays every path and says in plain words what is wrong.
4. Run `npm run pictures` to see which pictures the scene still needs. The game shows a dashed box until they arrive.
5. Run `npm run play` to have a browser play the game to the end on two phone sizes. Pictures of every screen go to `test/screens`.

## Lines

Put the English meaning above each line as `// ...`. A line is what the storyteller says, or `NAME: words` when a person speaks. Names are in `web/text.si.js`. `FRIEND` shows the name the player typed for their friend. Keep a line under 110 letters. Never join a Sinhala ending to `{player}`, `{friend}` or `{village}`.

| At the end of a line | What it does |
| --- | --- |
| `#bg:yard` | goes to a place: `places/yard`, and `places/yard-front` in front of the people if there is one |
| `#cast:nangi@left,nizam@right` | who is there; `@left`, `@middle` and `@right` can be left out. `#cast:` is nobody, `you` is the player |
| `#mood:nangi=sleepy` | changes a face to `people/nangi-sleepy` |
| `#night` `#rain` | darkens the place, or makes it rain, until the next `#bg` |
| `#nowheeler` | takes the three-wheeler out of the yard |
| `#show:bamboo` | shows `things/bamboo`, or lights up something that is already on the counter |
| `#day:3 #title:words` | the day, and the big title of a new scene |
| `#phone` `#phoneoff` `#photo` `#buzz` | messages from the future, and the phone shaking |

## Choices

```
How many lanterns do you promise? #toy:cards #answers:title on the answer page #bestword:words on the best card
+ [4 lanterns #sub:small print #big:4 #pt:2 #key:four #work:8 × 14 = 112; 112 − 96 = 16 #result:16 #unit:sticks left]
    ~ cash += 800
    What happens next.
```

Two to four cards. Each needs a picture (`#art:van`, which is `things/van` or the place of that name), big words (`#big:4`), or both. `#pt` is 0, 1 or 2, and exactly one card has 2. `#work` is the sums, which the test works out again. Numbers can come from the story, such as `{lanterns}`. Write `1500`; the game shows 1,500.

New things to remember are a `VAR` in `story/chapter1.ink`. Luck, such as rain, is in `chances` in `web/places.js`.
