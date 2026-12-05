# Wardrobe design

Clothing in Lexifera is a reward that is only for looks, and a way to learn German along the way. Every piece is a word
with an article and a colour, so owning and wearing clothes teaches `der`/`die`/`das`, plurals and adjective endings
("eine grüne Mütze", "grüne Stiefel") without a lesson.

## Pieces

A piece is a `Garment` (see the content contract): one slot, one colour, a stand-in shape and, later, an icon. The six
slots are hair, head, neck, top, legs and feet. Hair, top and legs are always filled; a hat, a scarf and shoes can come
off. A new game owns the starter pieces (four hair colours, a red T-shirt, blue trousers) and wears one of each.

## Where pieces come from

- **Jobs:** a job's reward may name a garment. In the German pack seven jobs give one when mastered.
- **The memory vault:** Die Archivarin sells a few pieces for keepsakes, each once.
- **Dialogs:** the `giveGarment` effect gives one, for a gift in a story.

The wardrobe remembers where each piece came from and says so on its page.

## The wardrobe page

A tab of the field guide and a line in the Esc pause list. Up and Down move along the pieces, slot by slot; Enter puts
one on or takes it off. The right pane shows the article in its gender's colour, the colour phrase, the English and
where the piece came from. The figure in the world is dressed again when the page closes.

## Stand-ins and art

Until Dean's illustrations exist, the figure is built from shapes per slot (`world/figures.nyx`). Each garment has an
`icon` field: once it names a drawing in the icon atlas, that piece uses it, one piece at a time. The lookbook showcase
(`LEXIFERA_SHOWCASE=outfits`) shows outfits side by side on plain paper for comparing them.

## Later

- A dye shop, so one piece comes in several colours.
- Skin tone and hair style, still without a character creator screen.
- More pieces per region, and quest-only pieces.
