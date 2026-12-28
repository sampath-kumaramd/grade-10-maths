# grade-10-maths

A story game in Sinhala that hides Grade 10 maths inside a life in Sri Lanka. This version has the opening and the bookshop from Chapter 1.

## Play it

```
npm install
npm start        # then open http://localhost:8080
npm test         # plays every path; checks the money, pictures and sums
```

## What is where

| To change | Edit |
| --- | --- |
| The story and its Sinhala | `story/chapter1.ink` (English meaning above each line) |
| Buttons, names and the answer page | `web/text.si.js` |
| What is in each place | `web/places.js` |
| A picture | replace its file in `web/art` (same name; people and places are 780 x 1520, people have a see-through background) |
| Things to touch: drawer, goods, calculator | `web/toys.js` |
| Colours and layout | `web/style.css` |

`npm run build` makes `web/chapters`, `web/vendor` and `web/fonts`. They are not kept in Git.

## Drawing the pictures again

The people and places are shaped in code with Blender's Python module (it needs Python 3.11), then `art/toon.py` turns them into flat 2D cartoon art with drawn outlines.

```
python3.11 -m venv art/v && art/v/bin/pip install -r art/requirements.txt
art/v/bin/python art/draw.py                      # every picture
art/v/bin/python art/draw.py people/shehan-grin   # one picture
```

This writes over the files in `web/art`, so don't run it for a picture that an artist has replaced.

## Using pictures from Gemini or an artist

Name each new picture after the one it replaces, such as `shehan-grin.png`, and put them in one folder. Any size works.

```
art/v/bin/python art/fit.py that-folder
```

This trims each picture, puts it where the old one stood, and saves it in `web/art`. People need a see-through or plain background. A replaced person stops blinking until a matching `-blink` picture is added.

The pictures now in the game were made in Gemini by the project owner and placed with this tool, so `art/draw.py` would draw over them. Only the blurry photo and the girl are still drawn by it. She is hidden until her new pictures arrive: add `'girl'` to `players` in `web/places.js`. Shehan's neutral face is a copy of his grin until its own picture arrives.

## Putting it online

Each change to the main branch is tested and put online by `.github/workflows/pages.yml` at https://sampath-kumaramd.github.io/grade-10-maths/. This needs Settings, Pages, Source set to GitHub Actions once. `web/share.jpg` is the picture shown when the link is shared.

## The player's own names

After the first screen the player can type their name, a friend's name and their village. A box left empty uses the name shown in grey. `asks` in `web/text.si.js` lists the questions and the grey hints, and each one is a `VAR` in the story file. To ask for something else, add a `VAR`, use it in a line as `{thing}`, and add it to `asks`. Never join a Sinhala ending to a name; `npm test` checks this. The names are saved only on the phone.
