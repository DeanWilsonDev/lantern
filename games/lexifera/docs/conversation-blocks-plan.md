# Conversation building blocks (PC18 plan)

Dean's idea (2026-12-09): build conversation up from its smallest blocks. A text to Mia is made by picking a subject
("I"), a verb ("met someone new", "made a new friend", "went out with") and an object ("Paulina"). Every block has an
English and a German form, and a block switches to German when it's appropriate, the way phrases do now. Everything
else in a conversation sits on top of these blocks. He added: the player **selects the blocks**, and the game turns the
selection into a properly formed sentence **afterwards**, in whichever language each part is in.

This plan covers the block layer and how it plugs into the conversation core (PC8 to PC14), the v2 flow redesign (PC17,
`fearless-hq` PR #419) and Sonder's knowledge record (PC3 and PC4). The Sonder side, which knows nothing about German, is
in `fearless-hq/projects/sonder-social-simulation-engine/statement-blocks.md`. Region 1 (Maplebrook) only, with Mia and
Paulina first. Adults only.

## The idea in one example

The player wants to tell Mia about Paulina. They pick three blocks:

| Subject | Verb | Object |
| --- | --- | --- |
| I | met | Paulina |

The game turns that into a sentence. What comes out depends on the German the player and Mia share:

| What the two share | Picked | What is sent |
| --- | --- | --- |
| Nothing in German | I, met, Paulina | I met Paulina. |
| *jemand Neues* only | I, met, someone new | I met jemand Neues. |
| *ich* and *treffen*, not *jemand Neues* | I, met, someone new | Ich habe someone new getroffen. |
| Everything | I, met, Paulina | Ich habe Paulina getroffen. |
| Everything, asked by Mia | you, met, Paulina (yes or no) | Hast du Paulina getroffen? |

Mia's answer is made the same way. If she asks "Who did you meet?", that question is the same blocks with the object
left open, so the player's answer is about what she asked.

## Blocks

A block is the smallest piece the player can pick. Blocks are pack content, in `talk/blocks.calamus`, and point at
the pack's existing words rather than copying them.

| Kind | What it is | German comes from |
| --- | --- | --- |
| `person` | someone the speaker can talk about: *I*, *you*, Mia, Paulina, and *someone new* (a person nobody has named; it matches any fact whose other person the listener doesn't know yet) | a pronoun table (`ich`/`mich`/`mir`, `du`/`dich`/`dir`, `sie`/`sie`/`ihr`, `er`/`ihn`/`ihm`); names stay as they are |
| `verb` | something that happened or is true | the pack's `actions/<verb>.calamus` (forms, `perfekt.helper`, `perfekt.participle`) |
| `thing` | something that isn't a person: *German*, *football* | the pack's lexicon (`article`, `noun`), or a fixed form |
| `question` | the open slot of a question: *who*, *what* | a table per case (`wer`/`wen`/`wem`, `was`) |

*I* and *you* are not people in the data. They are resolved against who is speaking and who is listening, so the same
block means the player when the player says it and Mia when Mia says it.

A verb block says how it fits a sentence and what it means in Sonder:

```
*   -
*     id : "meet"
*     kind : "verb"
*     action : "treffen"                  // forms and Perfekt from actions/treffen.calamus
*     english:
*       past : "met"
*       present : "meet"
*       presentThird : "meets"
*       base : "meet"                    // after "did": "Did you meet Paulina?"
*     object : "person"                  // what the object slot takes: person, thing, or none
*     germanCase : "akkusativ"           // the object's case; a preposition goes in germanPreposition
*     fact:
*       kind : "Interaction"
*       detail : "Conversation"
```

A verb with a preposition (`ausgehen mit` + dative) or a separable prefix (`kennen|lernen`) says so in its block. The
German forms come from the action file, so a verb is written once.

## Statements

What the player puts together is a **statement**:

```
Statement := act, subject, verb, object, tense, negated
act       := tell | ask-yes-no | ask-open | answer
tense     := past | present
```

A statement is a Sonder fact with a speech act on top. Subject, verb and object map straight onto a fact's `subject`,
`kind`/`detail` and `other` (Sonder's `statement-blocks.md` "Statements are facts"). That gives the rest for free:

- **Telling** a statement the speaker knows is telling that fact (PC3, PC4): the listener now knows it, it's on the
  told list, and gossip can carry it on.
- **Telling** a statement that matches no fact the speaker holds is a **lie** (PC13): a new fact with `isTrue = false`
  that `contradicts` the closest true one (same subject and verb, another object). The player can lie with blocks
  exactly as they can tell the truth. Whether they knew it was false is the speaker's knowledge, not the blocks'.
- **Asking** is a statement with a slot left open (`ask-open`), or with every slot filled and a yes or no wanted
  (`ask-yes-no`). That is the exchange key the v2 redesign needs: "who did you meet" asks `(you, meet, ?)`, and an
  answer is any statement that fills it. A dodge, a change of subject or a lie stay possible, weighted as in v2.
- **Tense** comes from the fact's time: something that happened is past, a trait or an opinion is present.

Statements are never stored. Facts are, and the shared-vocabulary flags are, so data grows only as it does now.

## Turning a statement into a sentence

The player never sees grammar. After they pick, the game renders the statement through a **frame** for its act and
tense, in the frame's language, filling the slots with each block's form in that language.

English frames:

| Act, tense | Frame | Example |
| --- | --- | --- |
| tell, past | S V-past O | I met Paulina. |
| tell, present | S V-present O | Mia likes football. |
| ask-yes-no, past | Did S V-base O? | Did you meet Paulina? |
| ask-open, past (object) | Who did S V-base? | Who did you meet? |

German frames (verb second; the Perfekt participle goes last):

| Act, tense | Frame | Example |
| --- | --- | --- |
| tell, past | S helper(S) O participle | Ich habe Paulina getroffen. |
| tell, past, sein verb | S helper(S) prep O participle | Ich bin mit Paulina ausgegangen. |
| tell, past, separable | S helper(S) O prefix+participle | Ich habe Paulina kennengelernt. |
| tell, present | S V(S) O | Mia mag Fußball. |
| ask-yes-no, past | helper(S) S O participle? | Hast du Paulina getroffen? |
| ask-open, past (object) | Q(case) helper(S) S participle? | Wen hast du getroffen? |

`helper(S)` is `haben` or `sein` in the subject's form, taken from `actions/haben.calamus` and `actions/sein.calamus`.
A pronoun object takes the verb's case (`Mia hat mich getroffen`, `Ich habe ihr geschrieben`). Negation adds `nicht`
before the participle, and *not* plus *did* in English, and arrives in a later slice.

Frames are code tables in the renderer, one per language, not free-form content. A language added later brings its own.

## When a block is in German

Each block is English or German **for one speaker talking to one listener**:

- The **player** says a block in German once they've collected its word (an action, a lexicon word, or the pronoun's
  phrase, such as *ich* from `ich-heisse`).
- **Someone else** says a block in German when they speak German well enough (`SharedWords.FLUENT_FROM`), or, for a
  learner like Mia, when the two share it. Sharing works as it does for phrases (PC12): a block becomes shared when
  either of them uses it with the other or the player teaches it. The flag is `vocab:<person>:<blockId>`, next to the
  phrase flags, and a block taught wrong becomes a running joke the same way.
- **Mia keeps a word list** (D-665, Dean 2026-12-09). She is a learner, and the player learns together with her, so she
  gets a saved list of the ids of the words and phrases she knows, each with the day she learnt it. Her German class
  adds to it every day she has one: her class follows the pack's course, so her Nth class adds what the course's Nth
  class teaches (filled lazily from the classes Sonder has counted, before she talks or texts). The player adds what
  they teach her. Words from the last three days are shaky, so she tries them on the player and asks about them. A block
  is in German between her and the player when both know its words. Only named learners keep a list; natives and the
  world's other people store nothing. Code: `game/learner-words.nyx` (`LearnerWords`, `BlockLanguage`).

The **frame** follows the verb. Grammar can't be half one language, but words can, as learners really talk:

- When the verb block is in German, the sentence uses the German frame, and any block not yet in German stays English
  inside it: *Ich habe someone new getroffen.*
- When the verb is in English, the English frame is used, and person and thing blocks that are in German drop in
  whole: *I met jemand Neues.* Pronouns only switch with the frame, so *Ich met Paulina* never happens.

Dean accepted this on 2026-12-09 (question B-1 below).

## The player's side

The reply bar keeps whole lines for acts that are one fixed thing (greet, thanks, bye, react, laugh, agree), and those
are still where whole German phrases come in. For anything with content, the player builds it:

1. **Tell** or **Ask** opens the block picker in place, over the phone or the talk, with the world still running.
2. The picker shows one row of slots, `who` → `did what` → `whom / what`, and offers chips for the next slot only:
   the subjects the player can talk about, then the verbs that fit that subject, then the objects that fit that verb.
   A chip shows the block's German if the player knows it and its English if not.
3. When the last slot is picked the line is sent, rendered as above. The player doesn't see a preview or the grammar:
   the formatted line appears in their bubble.
4. To answer a question, the picker opens with the slots the question fixed already filled, so answering "Who did you
   meet?" is one pick.

The best-weighted moves (v2) can be offered as **ready-made** statements on the bar as well, so a player in a hurry
taps one line and a player who wants to say something specific builds it. Nothing on screen shows a fact, a weight or
whether a statement is true.

## The other side

When Mia makes a move about a fact (v2 "a move about a fact fills its slots from the fact"), the fact becomes a
statement and is rendered by the same frames, from her side: her blocks in German where she has them with the player,
in her voice. Voice lines wrap a statement rather than replace it, with a `{statement}` slot: *"Guess what, {statement}!"*,
*"Okay so... {statement}"*. One fact then gives the same news in every voice and every mix of languages, and the line
library only has to hold the wrappers and the whole-line acts.

## The smallest starting set (region 1)

| Kind | Blocks | Pack words |
| --- | --- | --- |
| person | I, you, Mia, Paulina, someone new | pronoun table; *someone new* is a fixed form (`jemand Neues`, `jemand Neuem`) taught by `jemand` |
| verb | meet (`treffen`, Interaction Conversation), get to know (`kennenlernen`, LifeEvent Friends), go out with (`ausgehen` + `mit`, Interaction SharedExperience), like (`mögen`, Opinion), be together with (`zusammen sein` + `mit`, LifeEvent Together) | `treffen`, `kennenlernen`, `ausgehen`, `moegen`, `sein` and `zusammen` (actions and lexicon) |
| thing | German, football | `deutsch`, `fussball` |
| question | who (`wer`/`wen`/`wem`), what (`was`) | fixed table |

Five verbs, five people and two things, all words the pack already has, already say a lot: who met whom, who's seeing whom, who likes what, which is
most of what gossip and jealousy in region 1 are about. `lernen` (Mia learns German) joins when v2's experiences land: Sonder fact kind `Experience`, whose `other` is the activity tag, so *Mia, learn, German* is the fact her class leaves. Authored history (kind `History`) renders the same way when its facts have a verb block.

## Where the code goes

- `talk/blocks.calamus` (type `BlockSet`, contract `contract/sentence-block.nyx`: `SentenceBlock` and `Statement`), checked by `mist run check-content`: every block's action or
  lexicon word exists, every verb has its English forms and a fact mapping, every frame slot can be filled.
- `game/statement-blocks.nyx`: `StatementBlocks` with `Fits`, `Render(statement, germanBlocks)` and the English and
  German frames (built in B2); `ComposeChoices`, `FromFact` and `ToFact` come with B4 and B5.
- `game/shared-words.nyx` learns blocks next to phrases.
- Sonder (Nox) needs no new system: a statement is told or lied through the fact calls PC3, PC4 and PC13 already have.
  One host call, `FactMatching(subject, kind, detail, other)`, finds the fact a statement is about.
  Lying about another object needs one more: today `TellLie(liar, listener, truthId)` copies the true fact and only
  marks it untrue, so a lie that names Paulina where the truth names Mia would still name Mia. B4 adds
  `TellLieAs(liar, listener, truthId, subject, kind, detail, other)`, which registers the lie the same way (the `lies`
  list, `contradicts`, the listener's belief) with the statement's parts in place of the truth's, so PC13's detection is
  unchanged.
- The picker lives in the phone reply bar first, then the talk options.
- Built in B4: `game/statement-facts.nyx` (`StatementFacts`: a statement's fact parts from either side, `Tell`,
  `Answer` from what the answerer believes), Sonder's `FactMatching` and `TellLieAs` (a lie with no truth to stand in
  for is made up from nothing: believed, never caught), the phone's Tell and Ask rows opening the picker
  (`PhoneMode` page `build`, showcase `blocks:<person>:<tell|ask>:<who>:<verb>:<whom|?>:<parts>`), and
  `TextChats.SendStatement`. A built text keeps its statement as its line id, `block:<act>:<subject>:<verb>:<object>`,
  so saves need nothing new. A question nobody can answer from what they know gets an `answer` line until B5 gives
  people their own moves about facts. German blocks the player sends a learner go on the learner's list.

## Slices

Each is one small PR, tested with `mist run test-affected`.

| Story | Slice | Needs |
| --- | --- | --- |
| PC18 B0 | This plan, the Sonder doc, the board and a decision | |
| PC18 B1 | Block data: `talk/blocks.calamus`, the starting set, the content check, missing words added | B0 |
| PC18 B2 | Render: statements to English and German sentences, frames for tell and ask in past and present; a rule test that renders every starting statement in all four stages of the table at the top | B1 |
| PC18 B3 | Blocks in German per speaker and listener: block flags in shared words, the frame-follows-the-verb rule, Mia's class blocks | B2, PC17 experiences |
| PC18 B4 | The picker in the phone: Tell and Ask build a statement for Mia's and Paulina's texts; telling and lying go through facts (`FactMatching`, `TellLieAs`); answering a question pre-fills | B3 |
| PC18 B5 | People's moves about facts render through blocks, voice lines wrap `{statement}` | B4, PC17 |
| PC18 B6 | The picker in talks face to face | B5 |

PC17 (the v2 flow) and this plan meet in B4 and B5. A v2 move (`ConversationMove` in `game/conversation-moves.nyx`) carries the fact it is `about`; B5 renders that fact through the frames instead of a keyed line. The thread doing PC17 owns how moves are weighted; this plan owns
how a move's content is put into words.

## Questions for Dean

Dean answered all three on 2026-12-09 ("yes those work"):

- **B-1. A mixed sentence.** The frame follows the verb; nouns and names drop in whole, as above.
- **B-2. Blocks next to whole lines.** Whole lines stay for greetings, thanks, reactions and other fixed acts; blocks
  for anything with content. This updates the 2026-12-08 "the player picks whole lines" answer for content.
- **B-3. Tenses.** Past (Perfekt) and present first; plans come with the plans slice of the picker.

## Decision

D-664 (this plan) is in `docs/decisions.md`.
