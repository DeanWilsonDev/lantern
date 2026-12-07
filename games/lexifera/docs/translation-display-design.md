# How Lexifera shows English

Dean, 2026-12-07: "can we work out a more clever way of showing english translations in the UI than just putting them
in brackets afterwards?" His ideas: a separate English box that comes up only when a new concept is explained, a pop-up
card for each new word when it is taught, small glosses sitting on top of stray words in a sentence (like furigana), and
cleaning up how text and information are shown in general, with lists and elements in the world.

This plan covers region 1 (Maplebrook and its surroundings) and Sternheim only, home town first. It changes how English
is shown, not when German is taught. Decisions D-611..D-614 (provisional, not reviewed by Dean).

Mock-ups are in project files `lexifera-translations/mocks/`, painted over real screenshots.

## What the game does now

English sits beside German in five ways, and the player can't tell them apart:

| Where | What it shows now | Problem |
| --- | --- | --- |
| Talk bubble (`ui/talk-bubble.chaos`) | The whole line's English in brackets under the German (`SetTalkMeaning`) | Doubles the bubble's height and gives the answer to every word, even known ones |
| Talk choices (`rules/topic-talk.nyx` `OfferMoves`) | `Ich wohne in Sternheim.  (I live in Sternheim.)` | Every choice is twice as long; the player reads the English and skips the German |
| Dialog box (signs, narration, Sternheim people) | `"Komm, setz dich!" (Come, sit down!)` written into the content; 22 lines in home people and Social, 23 in Sternheim dialogs | Fixed in the text: it never goes away as the player learns |
| Class input (`modes/class-mode.nyx`) | `Hallo! Ich bin … (Hello! I'm …)` heading plus an "English?" button | The one place English is a choice, but it looks different from everything else |
| Desk lesson (`modes/study-mode.nyx`) | One run-on line: `Ich heiße … = My name is … · Tschüss! = Bye! · …` | Hard to scan; nothing says which are new |
| Pen-pal texts and Social posts | English with German in quotes ("Ich heiße Paulina": "my name is Paulina") | Fine: a friend explaining in a text is natural. Kept |

What is already right, and stays:

- The memory card is the one measure of knowing a word (D-555). `TalkLevel:::GlossShown` already says a word "keeps its
  English" while its card is below step 2 or lapsed.
- The dialog box already colours each word by how well it is known (`word-unknown`, `word-learning`, `word-learnt`).
- A Leerstelle keeps its English back on purpose: the player works it out from context (D-458, D-486).
- English talks in Maplebrook are plain English, with no German and no glosses (D-584).

## Four patterns

Every piece of English in a German context uses one of these four, and nothing else. Brackets go.

### 1. Word glosses (D-611)

Small English sitting on top of a German word, like furigana. `1-ruby-glosses-ida.png`.

- **When:** a German line (bubble, choice, dialog, sign label, German text message) has a word or phrase whose card is
  new, learning (step 0 or 1) or lapsed. Only those words get one; the rest of the line stands alone.
- **A phrase is one gloss.** A phrase the pack knows (`Freut mich!`, `Wie geht's?`) gets one gloss across all its words
  ("nice to meet you"), never one per word, so it never reads as word-by-word nonsense.
- **Colour:** the glossed word takes the `word-learning` blue, the gloss sits above in the same blue at 12-15 points.
- **Never on a Leerstelle** while it is being asked. After it is worked out it is a new word (pattern 3), then glossed
  like any other learning word.
- **Goes away** word by word, when that word's card reaches step 2. A lapsed card brings it back until the next right use.
- **Too many:** when more than half of a line's words would be glossed, the line gets a translation note (pattern 2)
  instead, because a forest of glosses is harder to read than one English line.

### 2. The translation note (D-612)

A separate card pinned under the speech bubble with the whole line's English, and when it helps, one short line on why.
`2-translation-note-mia.png`.

- **When:** only when a line teaches something as a whole: a taught phrase in Mia's or Mrs Summer's talks, a class
  scene line, a grammar point, an idiom whose words don't add up, or the "too many glosses" case above.
- **Content:** the line's English, and an optional `explain` line written in the content ("After dann, the verb comes
  next.").
- **Goes away** when the phrase's (or the grammar point's) card reaches step 2. A line with nothing to teach never has
  one: the street talk that is all known words shows German only.
- **Class input** uses the same note in place of today's heading and "English?" button: the note shows by itself for
  lines the player can't follow yet, and nothing has to be asked for.

### 3. The new-word card (D-613)

When a word or phrase is taught for the first time (`Progress.TeachCard` on a new card), its card slides in at the
right side, like a page of the field guide. `3-new-word-card-lotte.png`.

- **Shows:** the German big, with its article in the gender colour; the English; a one-line description or example from
  the lexicon; its topic chip; where it came from ("Worked out from Lotte · in your field guide").
- **Never blocks:** the talk goes on beneath it. It leaves on its own after a few seconds or at the next pick. Several
  at once queue, one at a time; more than three in a row (a class teaching a scene's words) become one list card
  ("4 new words") instead.
- **Same rows everywhere:** the desk lesson, the class's new words and the field guide use the same word row (German,
  English, kind, a "new" chip). `4-desk-lesson-as-a-list.png`.
- **Replaces** the "New in your field guide" toast and the "New: hallo, Kurs, Willkommen" line in the class.

### 4. Lists and the world (D-614)

Information the player scans goes in a list, and words that belong to a place go on that place.
`5-sign-in-the-world.png`.

- **Signs:** reading a sign shows its German on a label over the sign itself, with the English gloss while it's new,
  and the dialog box stays in one language. This replaces `Lindentown (Lindenstadt)`. The English road's sign fade
  (D-442) decides which language the sign is written in; the gloss only appears on German.
- **Stage directions** in brackets ("(Sort the city's nouns by der, die and das.)", "(Build what you'd say at the ticket
  desk.)") become the hint line at the bottom of the panel, where key hints already sit.
- **Lists:** the desk lesson, the moving checklist, opening hours and the café menu read as rows, not sentences.

## The English ladder

One rule ties every pattern to the memory card, so English disappears as the player learns, everywhere at once:

| Card | In a German line |
| --- | --- |
| No card, being asked (Leerstelle) | No English: the player works it out |
| No card, just taught | New-word card, then glossed |
| Step 0-1, or lapsed | Glossed |
| Step 2 and up | German only |
| A phrase or grammar point being taught | Translation note until its card reaches step 2 |

`TalkLevel:::GlossShown` is the rule; the patterns only draw it.

## What doesn't change

- English talks stay English. Pen-pal texts and Social posts in English stay as written.
- Leerstellen, the Fassung bar only in German talks (D-584), the reply bar with no free typing.
- The Review app asks are the test: they never show glosses.
- The Kalam field-guide look and its palette tokens (`global.cosmos`).

## Slices

Each is a small PR, region 1 and Sternheim only.

1. **G1 Glosses in the talk bubble.** The rule set gives the bubble the glosses for the line's learning words and
   phrases; the bubble draws each row as words with glosses on top. A line with too many gets the translation note
   instead. The bracket line goes.
2. **G2 Glosses on talk choices.** `TopicTalk.OfferMoves` stops adding `(English)`; choices draw glosses on their learning
   words.
3. **G3 The translation note.** An optional `explain` on taught lines and phrases; the note card under the bubble for
   taught talks (Mia, Mrs Summer) and class input; the "English?" button goes.
4. **G4 The new-word card.** The card component, its queue, the list card for many; replaces the field-guide toast.
5. **G5 Word rows for the desk and class.** The desk lesson and the class's new words become word lists.
6. **G6 Content without brackets.** Move the bracketed English out of region 1 and Sternheim content (dialogs, people,
   Social) into gloss or note fields, and stage directions into hints. A content check refuses new bracketed English.
7. **G7 Signs in the world.** Sign labels with glosses over the sign; the dialog stays one language.

## Open questions for Dean

- Should the player be able to peek at the glosses of a step-2 word (hold a key), or is "it's gone, you know it" right?
  The plan says gone, since a peek key is another shortcut doing a menu's job.
- Should glosses show in German text messages on the phone, or should those stay a reading test?
