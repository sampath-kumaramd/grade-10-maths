// What is stacked in each place, back to front. "@name" is where that person stands, if they are in the scene.
// Every picture is the full stage, so nothing needs positioning. To change a picture, replace its file in web/art.
export const places = {
  title:   ['places/title'],
  bedroom: ['places/bedroom', '@you-bed', 'places/bedroom-front'],
  kitchen: ['places/kitchen', '@amma', '@thaththa', 'places/kitchen-front'],
  drawer:  ['places/drawer-closed', 'places/drawer-open'],
  shop:    ['places/shop', '@siripala', 'places/shop-front', 'things/shop-packs', 'things/shop-bigpack', 'things/lantern-a', 'things/lantern-b', 'things/lantern-c', '@shehan'],
};
// Who the player can be. Add 'girl' when her pictures match the new style: girl-happy and the three girl-bed ones.
export const players = ['boy'];
// The face a person shows until the story says otherwise.
export const usual = { you: 'neutral', amma: 'worried', thaththa: 'worried', siripala: 'neutral', shehan: 'neutral' };
// Lanterns that swing when touched: where they hang, as % of the stage (x, y of the middle, size), and where the string starts.
export const swings = { 'things/lantern-a': [19, 14, 24], 'things/lantern-b': [52, 11, 20], 'things/lantern-c': [85, 14, 26] };
