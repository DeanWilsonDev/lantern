# Lexicon words the player collects

A pack has two kinds of word move. **Learnset words** belong to a monster: a short, hand-picked list at fixed levels,
which make the monster what it is and hold its level back until they are mastered (D-357). **Lexicon words** are the
pack's big shared vocabulary, grouped by topic (the monster types) and by band (1 to 5, how hard a word is). This page is
about the second kind.

## The problem

Lexicon words used to come to a monster on their own: first one per level, then one per mastered word (D-351). That gave
every monster a long list it could never work through, nothing to aim for, and no reason to master a word beyond the
next one arriving.

## The design

### The player collects words

Lexicon words are the player's. They go into the player's collection, the way a game keeps the moves a player has found,
and stay there whichever monsters come and go. They come from playing:

| Source | What it gives | Status |
| --- | --- | --- |
| Trainers | The first time a trainer is beaten, it teaches one or two words of its monsters' topics (a gym leader three). | Built |
| Word scrolls | A Wortrolle, found in bags or bought in Sternheim, teaches three words of one monster's topic. | Built |
| Minigames | A word as a prize. | Next |
| People | A person teaches a word once the player can read them. | Next |

A source teaches the first words of the topic's list the player doesn't have yet, from the easiest band the source
allows, so words come in a sensible order and never repeat.

### A monster uses the words of its topic

A monster can use every collected word of **its own topic**, up to **its band** (`Growth:::PoolLevel`: one band per ten
levels, plus one per evolution). The word chooser on the team screen lists those beside its learnset words, unmastered
words first. That keeps the list to the words that matter for that monster, tens rather than thousands; the whole
collection lives in the compendium's dictionary.

### Mastery is the player's

Landing a lexicon word counts for the player: 3 landings for word level 2 and 8 to master it, as for any word, but shared
by every monster that can use the word. Mastering "Chefin" with one Arbeit monster masters it for all of them, because the
player is the one who learned it.

Learnset words stay per monster and keep gating levels: a monster still has to master its own words to grow.

### Why master lexicon words

- **Topic ranks.** Every 25 mastered words of a topic raise that topic's rank, up to 10. Each rank makes the player's
  monsters of that type hit 2% harder. The team screen shows the rank.
- **Gates** (next): a gate or gym can ask for a number of mastered words of a topic.
- **People** who speak only German become readable as the player masters the words they use; the text boxes already
  colour words by what the player knows.
- **Reviews** (later): a mastered word can fade and come back for a quick review, so it sticks.

## Saves

Save format 5 keeps the collection (`collectedWords`, each with where it came from) and the player's landings per
lexicon word (`wordLandings`). An older save's monsters' lexicon words join the collection, each with the most landings
any monster had for it.

## Not chosen

Making every lexicon word a learnset word: about 10,500 words at about 12 per monster would need around 875 monsters,
and a learnset works best as a monster's identity.
