// පළවෙනි පරිච්ඡේදය: වෙසක් එකට දවස් දහයයි. (Chapter 1: Ten days to Vesak)
// This file lists the scenes and everything the chapter remembers. The words are in story/scenes, one file per scene.
// How to write a scene: story/README.md

// Names the player can change on the first screen. {player}, {friend} and {village} put them in a line.
// Never join a Sinhala ending to a name (not {player}ගේ or {village}ේ), because it goes wrong with other names. Use a separate word
// after it, such as "{village} පැත්තේ", or a comma.
VAR player = "කසුන්"
VAR friend = "ෆාසිල්"
VAR village = "කොලොන්ගොල්ල"
VAR cash = 1000
VAR goal = 4500
VAR lanterns = 0
VAR score = 0
VAR board = 0 // the price on the cardboard at the junction; it comes back in the photo
VAR order = 0 // how many lanterns the temple orders
VAR price = 0 // the price of one temple lantern
VAR owes = false // did not share fairly with the two friends
VAR rain = false // on the night of day nine; the game decides at the start, see chances in web/places.js

INCLUDE scenes/01-opening.ink
INCLUDE scenes/02-bookshop.ink
INCLUDE scenes/03-bamboo.ink
INCLUDE scenes/04-junction.ink
INCLUDE scenes/05-temple.ink
INCLUDE scenes/06-borrow.ink
INCLUDE scenes/07-sky.ink
INCLUDE scenes/08-promise.ink
INCLUDE scenes/09-vesak.ink
INCLUDE scenes/10-key.ink
INCLUDE scenes/11-longbook.ink
INCLUDE scenes/12-emptyyard.ink
INCLUDE scenes/13-photo.ink

-> opening
