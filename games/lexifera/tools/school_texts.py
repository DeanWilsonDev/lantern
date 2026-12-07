"""Placeholder writing for the three language schools in Sternheim, their people and the rival's scenes.

Everything here is a stand-in, to be rewritten: names, profiles, lines. tools/schools.py turns it into content files.
Lines a rival says before Sternheim are English, or German with an English gloss in brackets, since the player has no
German yet; the immersion school's people only ever speak German.
"""

PERSONALITY_NAMES = ("socialDrive", "attachmentStyle", "stressResponse", "decisionBasis", "stabilityNeed",
                     "riskTolerance", "partnerExclusivity", "relationshipPriority", "selfishness")

SCHOOLS = [
    {
        "id": "abendschule",
        "displayName": "Volkshochschule Sternheim",
        "kind": "evening",
        "headline": "evening classes for working people",
        "profile": [
            "Dear applicant, the Volkshochschule Sternheim teaches German in the evenings, after work, for anyone who lives here or means to.",
            "Our students are workers, parents and retired people from all over the world. We learn together and look after each other.",
            "Friends made here stand by you: allies help more for our students.",
        ],
        "areaId": "sternheim-vhs",
        "classTime": "evening",
        "allyBonusPercent": 150,
        "order": 1,
    },
    {
        "id": "akademie",
        "displayName": "Akademie Grammatica",
        "kind": "academy",
        "headline": "a strict grammar academy",
        "profile": [
            "Dear applicant, the Akademie Grammatica teaches German as it should be taught: every rule, every ending, every case, in order.",
            "Our students are ambitious, and our standards are high. Not everyone finishes the course.",
            "Our students see the rules for longer: a word's tip stays with its question until the word is well known.",
        ],
        "areaId": "sternheim-schule",
        "classTime": "morning",
        "tipWordLevel": 3,
        "order": 2,
    },
    {
        "id": "sprachhaus",
        "displayName": "Sprachhaus am Markt",
        "kind": "immersion",
        "headline": "German only, from the first day",
        "profile": [
            "Dear applicant, at the Sprachhaus am Markt nobody speaks anything but German, from the first day. Not in class, not in the café, not with each other.",
            "Our students are travellers and artists who would rather jump in than read the instructions.",
            "You will learn faster, and you will have to: more experience from every fight, and no English in brackets once you have your first badge.",
        ],
        "areaId": "sternheim-cafe",
        "classTime": "afternoon",
        "experiencePercent": 125,
        "glossesUntilBadges": 1,
        "order": 3,
    },
]

PEOPLE = [
    {"id": "herr-brandt", "name": "Herr Brandt", "sex": "man", "age": 61, "role": "teacher", "school": "abendschule",
     "headline": "teacher, ran a print shop for thirty years", "languages": {"de": 12, "en": 6},
     "personality": (0.7, 0.6, 0.6, 0.5, 0.7, 0.3, 0.6, 0.5, 0.2),
     "lines": ["Guten Abend! Ich bin Herr Brandt. Ich unterrichte hier am Abend. (Good evening! I'm Mr Brandt. I teach here in the evenings.)",
               "Wer müde ist, lernt trotzdem. Das ist die Volkshochschule. (Even tired people learn. That's the Volkshochschule.)"]},
    {"id": "tomasz", "name": "Tomasz", "sex": "man", "age": 34, "role": "rival", "school": "abendschule",
     "headline": "warehouse worker from Gdańsk", "languages": {"pl": 12, "en": 5, "de": 1},
     "personality": (0.6, 0.5, 0.4, 0.4, 0.6, 0.6, 0.6, 0.6, 0.4),
     "reply": ('Arbeitest du auch?', ['Ja, ich arbeite.', 'Ich heiße Abend.', 'Am Bahnhof, bitte.'], 0),
     "lines": ["Ich arbeite am Tag und lerne am Abend. Und du? (I work in the day and study in the evening. And you?)",
               "Nächste Prüfung: Ich bin schneller! (Next exam: I'll be faster!)"]},
    {"id": "rosa", "name": "Rosa", "sex": "woman", "age": 58, "role": "classmate", "school": "abendschule",
     "headline": "retired nurse from Lisbon", "languages": {"pt": 12, "en": 4, "de": 1},
     "personality": (0.8, 0.7, 0.6, 0.6, 0.7, 0.3, 0.7, 0.7, 0.1),
     "lines": ["Hallo! Ich bin Rosa. Meine Enkel wohnen hier. (Hello! I'm Rosa. My grandchildren live here.)",
               "Ich lerne Deutsch für sie. (I'm learning German for them.)"]},
    {"id": "kwame", "name": "Kwame", "sex": "man", "age": 41, "role": "classmate", "school": "abendschule",
     "headline": "bus driver from Accra", "languages": {"en": 12, "tw": 12, "de": 2},
     "personality": (0.7, 0.6, 0.7, 0.5, 0.6, 0.5, 0.6, 0.6, 0.3),
     "lines": ["Ich bin Kwame. Ich fahre den Bus Nummer sieben. (I'm Kwame. I drive the number seven bus.)",
               "Steig ein, wenn du willst! (Get on if you like!)"]},
    {"id": "linh", "name": "Linh", "sex": "woman", "age": 29, "role": "classmate", "school": "abendschule",
     "headline": "cook from Hanoi", "languages": {"vi": 12, "en": 3, "de": 1},
     "personality": (0.4, 0.5, 0.5, 0.6, 0.6, 0.5, 0.7, 0.5, 0.3),
     "lines": ["Ich koche im Restaurant am Hafen. (I cook in the restaurant by the harbour.)",
               "Deutsch ist schwer. Kochen ist leicht. (German is hard. Cooking is easy.)"]},

    {"id": "frau-doktor-kessler", "name": "Frau Dr. Kessler", "sex": "woman", "age": 52, "role": "teacher", "school": "akademie",
     "headline": "teacher, wrote a grammar book", "languages": {"de": 12, "en": 10, "la": 8},
     "personality": (0.4, 0.5, 0.6, 0.3, 0.8, 0.2, 0.7, 0.4, 0.4),
     "lines": ["Guten Tag. Dr. Kessler. Der Dativ wartet nicht. (Good afternoon. Dr Kessler. The dative doesn't wait.)",
               "Regeln zuerst, dann Gefühle. (Rules first, then feelings.)"]},
    {"id": "victoria", "name": "Victoria", "sex": "woman", "age": 22, "role": "rival", "school": "akademie",
     "headline": "law student from Edinburgh", "languages": {"en": 12, "fr": 6, "de": 1},
     "personality": (0.6, 0.4, 0.5, 0.3, 0.5, 0.7, 0.5, 0.4, 0.6),
     "reply": ('Welcher Artikel passt? ___ Buch', ['das Buch', 'der Buch', 'die Buch'], 0),
     "lines": ["Ich habe alle Regeln gelernt. Alle. (I've learned all the rules. All of them.)",
               "Du auch? Wir werden sehen. (You too? We'll see.)"]},
    {"id": "hiroshi", "name": "Hiroshi", "sex": "man", "age": 25, "role": "classmate", "school": "akademie",
     "headline": "engineering student from Osaka", "languages": {"ja": 12, "en": 5, "de": 2},
     "personality": (0.3, 0.6, 0.5, 0.4, 0.7, 0.4, 0.7, 0.5, 0.3),
     "lines": ["Ich bin Hiroshi. Ich mag Tabellen. (I'm Hiroshi. I like tables.)",
               "Die Adjektivendungen habe ich in einer Tabelle. Willst du sie sehen? (I have the adjective endings in a table. Want to see it?)"]},
    {"id": "amara", "name": "Amara", "sex": "woman", "age": 20, "role": "classmate", "school": "akademie",
     "headline": "medical student from Lagos", "languages": {"en": 12, "yo": 12, "de": 2},
     "personality": (0.7, 0.6, 0.6, 0.5, 0.6, 0.5, 0.6, 0.6, 0.3),
     "lines": ["Hallo, ich bin Amara. Ich will hier Medizin studieren. (Hello, I'm Amara. I want to study medicine here.)",
               "Dafür brauche ich C1. Also los! (I need C1 for that. So let's go!)"]},
    {"id": "mateo", "name": "Mateo", "sex": "man", "age": 23, "role": "classmate", "school": "akademie",
     "headline": "physics student from Seville", "languages": {"es": 12, "en": 7, "de": 1},
     "personality": (0.6, 0.5, 0.4, 0.5, 0.4, 0.7, 0.4, 0.5, 0.4),
     "lines": ["Mateo. Physik. Und Deutsch, leider. (Mateo. Physics. And German, sadly.)",
               "Der, die, das: ohne Logik! (Der, die, das: no logic!)"]},

    {"id": "jonas", "name": "Jonas", "sex": "man", "age": 35, "role": "teacher", "school": "sprachhaus",
     "headline": "teacher and actor", "languages": {"de": 12, "en": 9},
     "germanOnly": True,
     "personality": (0.9, 0.6, 0.7, 0.7, 0.3, 0.8, 0.4, 0.6, 0.3),
     "lines": ["Hallo! Ich bin Jonas. Hier sprechen wir nur Deutsch. Nur! (Hi! I'm Jonas. Here we only speak German. Only!)",
               "Hände, Füße, Gesichter: alles hilft. (Hands, feet, faces: it all helps.)"]},
    {"id": "noa", "name": "Noa", "sex": "woman", "age": 26, "role": "rival", "school": "sprachhaus",
     "headline": "travelling painter from Haifa", "languages": {"he": 12, "en": 9, "de": 1},
     "germanOnly": True,
     "personality": (0.8, 0.5, 0.5, 0.7, 0.3, 0.8, 0.5, 0.5, 0.4),
     "reply": ('Malst du auch?', ['Nein, ich male nicht.', 'Ich bin zwölf Uhr.', 'Danke, gut.'], 0),
     "lines": ["Ich male die Stadt. Und ich lerne schneller als du! (I'm painting the city. And I learn faster than you!)",
               "Kein Englisch! Nur Deutsch! (No English! Only German!)"]},
    {"id": "sven", "name": "Sven", "sex": "man", "age": 31, "role": "classmate", "school": "sprachhaus",
     "headline": "musician from Bergen", "languages": {"no": 12, "en": 10, "de": 2},
     "germanOnly": True,
     "personality": (0.6, 0.5, 0.6, 0.6, 0.4, 0.6, 0.5, 0.5, 0.3),
     "lines": ["Ich bin Sven. Ich spiele Gitarre am Hafen. (I'm Sven. I play guitar at the harbour.)",
               "Komm mal zuhören! (Come and listen sometime!)"]},
    {"id": "yasmin", "name": "Yasmin", "sex": "woman", "age": 24, "role": "classmate", "school": "sprachhaus",
     "headline": "dancer from Marrakesh", "languages": {"ar": 12, "fr": 9, "de": 1},
     "germanOnly": True,
     "personality": (0.7, 0.6, 0.5, 0.7, 0.4, 0.7, 0.6, 0.6, 0.2),
     "lines": ["Ich tanze im Theater. Deutsch tanzt auch, oder? (I dance at the theatre. German dances too, doesn't it?)",
               "Die Verben am Ende: wie ein Schritt zurück! (The verbs at the end: like a step back!)"]},
    {"id": "pablo", "name": "Pablo", "sex": "man", "age": 27, "role": "classmate", "school": "sprachhaus",
     "headline": "photographer from Valparaíso", "languages": {"es": 12, "de": 1},
     "germanOnly": True,
     "personality": (0.5, 0.5, 0.5, 0.6, 0.4, 0.7, 0.5, 0.5, 0.4),
     "lines": ["Pablo. Ich mache Fotos. Darf ich? (Pablo. I take photos. May I?)",
               "Lächeln! Gut! (Smile! Good!)"]},
]

RIVAL_SCENES = {
    "tomasz": [
        ("meet", "feldweg", 0, [
            "Hey! You've got the same letter as me. The Volkshochschule in Sternheim, right?",
            "I'm Tomasz. Warehouse in the day, German at night. That's the plan, anyway.",
            "I'm walking there too. Let's see who passes the first exam first. Good luck!",
        ]),
        ("badge-1", "", 1, ["Your first badge? Me too. Mine was yesterday, though. (Ha.)"]),
        ("badge-3", "", 3, ["Drei Abzeichen! Ich auch. Wir sind gleich schnell. (Three badges! Me too. We're just as fast.)"]),
        ("badge-6", "", 6, ["Ich habe jetzt die Aufenthaltserlaubnis. Und du? (I have my residence permit now. And you?)"]),
        ("badge-9", "", 9, ["Nach der Arbeit lerne ich jeden Abend. Du bist trotzdem schneller. Respekt."]),
        ("badge-12", "", 12, ["Zwölf. Wir haben es geschafft, alle beide. Ein Bier?"]),
    ],
    "victoria": [
        ("meet", "feldweg", 0, [
            "Oh. You're going to Sternheim too? The Akademie Grammatica, I suppose. Everyone serious goes there.",
            "Victoria. I've already learned the articles. All of them. Have you?",
            "Don't fall behind. I won't wait.",
        ]),
        ("badge-1", "", 1, ["One badge. That's a start. I've learned the dative already."]),
        ("badge-3", "", 3, ["Drei Abzeichen? Nicht schlecht. Aber deine Endungen... (Three badges? Not bad. But your endings...)"]),
        ("badge-6", "", 6, ["Sechs. Gleichstand. Das gefällt mir nicht."]),
        ("badge-9", "", 9, ["Ich gebe es zu: Du bist gut. Sehr gut sogar."]),
        ("badge-12", "", 12, ["Zwölf. Du warst die ganze Zeit mein bester Grund zu lernen. Danke."]),
    ],
    "noa": [
        ("meet", "feldweg", 0, [
            "Hallo! Du auch nach Sternheim? Sprachhaus? (Hello! You going to Sternheim too? The Sprachhaus?)",
            "Ich bin Noa. Nur Deutsch, okay? Kein Englisch! (I'm Noa. Only German, okay? No English!)",
            "Wer zuerst da ist, gewinnt! (Whoever gets there first wins!)",
        ]),
        ("badge-1", "", 1, ["Ein Abzeichen! Ich auch! Jetzt ohne Klammern, ja? (One badge! Me too! No brackets now, yes?)"]),
        ("badge-3", "", 3, ["Drei! Ich male gerade den Hafen. Du lernst schnell."]),
        ("badge-6", "", 6, ["Sechs Abzeichen. Ich träume jetzt auf Deutsch. Du auch?"]),
        ("badge-9", "", 9, ["Neun. Manchmal vergesse ich, dass Deutsch nicht meine Sprache war."]),
        ("badge-12", "", 12, ["Zwölf! Komm, ich male dich. Als Sieger. Oder als Freund?"]),
    ],
}

RIVAL_ON_THE_ROAD = {
    "tomasz": ["See you in Sternheim. Don't get lost!"],
    "victoria": ["Shouldn't you be studying?"],
    "noa": ["Bis bald in Sternheim! (See you soon in Sternheim!)"],
}

RIVAL_LOOKS = {
    "tomasz": ("4A6A8A", "2E2E36", "C9A060"),
    "victoria": ("8A2A3A", "F0E6D2", "B05A2A"),
    "noa": ("D8A030", "3A3A4A", "1E1A18"),
}

# How many classes a student needs for each half-CEFR step of German, by school: the immersion school is quickest.
# A person may set their own "classesPerStep".
CLASSES_PER_STEP = {
    "abendschule": 6,
    "akademie": 5,
    "sprachhaus": 4,
}

# Where each rival is when they aren't at their school: (areaId, (x, z), weekdays, dayParts, activity, urgency,
# importance, what they're doing, facing). A high importance means they're hard to pull away.
RIVAL_OUTINGS = {
    "noa": ("sternheim-hafen", (5, 5), ["saturday", "sunday"], ["morning", "afternoon"], "out", 0.3, 0.8, "painting the harbour", "east"),
    "tomasz": ("sternheim-bahnhof", (20, 27), ["monday", "tuesday", "wednesday", "thursday", "friday"], ["morning", "afternoon"], "work", 0.6, 0.7, "loading parcels", "south"),
    "victoria": ("sternheim-markt", (42, 12), ["saturday", "sunday"], ["afternoon", "evening"], "out", 0.2, 0.4, "reading on the market square", "west"),
}

# Who each person is drawn to (contract/person-attraction.nyx): their own trait tags, the tags they like (or dislike,
# below 0), the personality they like in someone (the player's is their Schatten's), how easily they find anyone
# attractive, and the sexes they could fall for (empty: not looking). Teachers don't date their students. Each liked
# personality sits at least 0.2 from the middle, so a Schatten that is still finding itself draws nobody. Placeholder.
ATTRACTION = {
    "herr-brandt": (["ageFaced", "memorableVoice"], {"stillPresence": 0.4}, {"stabilityNeed": 0.7}, 0.2, []),
    "tomasz": (["imposing", "unremarkablyDressed"], {"highEnergy": 0.6, "unkempt": -0.4}, {"riskTolerance": 0.7, "socialDrive": 0.75}, 0.5, ["woman"]),
    "rosa": (["soft", "memorableVoice"], {"wellGroomed": 0.3}, {"relationshipPriority": 0.7}, 0.3, []),
    "kwame": (["imposing", "stillPresence"], {"memorableVoice": 0.5, "restlessPresence": -0.3}, {"relationshipPriority": 0.7, "stabilityNeed": 0.7}, 0.5, ["woman"]),
    "linh": (["slight", "lowEnergy"], {"stillPresence": 0.6, "highEnergy": -0.3}, {"socialDrive": 0.3, "stabilityNeed": 0.7}, 0.4, ["man", "woman"]),
    "frau-doktor-kessler": (["wellGroomed", "ageFaced"], {"wellGroomed": 0.5}, {"stabilityNeed": 0.8}, 0.2, []),
    "victoria": (["strikinglyDressed", "highEnergy"], {"strikingFeature": 0.5, "nondescriptVoice": -0.4}, {"riskTolerance": 0.75, "socialDrive": 0.7}, 0.6, ["man", "woman"]),
    "hiroshi": (["slight", "nondescriptVoice"], {"stillPresence": 0.5}, {"stabilityNeed": 0.7, "relationshipPriority": 0.7}, 0.4, ["woman"]),
    "amara": (["strikingFeature", "highEnergy"], {"memorableVoice": 0.6}, {"socialDrive": 0.7, "relationshipPriority": 0.7}, 0.6, ["man"]),
    "mateo": (["wiry", "restlessPresence"], {"strikinglyDressed": 0.5, "lowEnergy": -0.3}, {"riskTolerance": 0.7, "stabilityNeed": 0.3}, 0.6, ["woman", "man"]),
    "jonas": (["memorableVoice", "highEnergy"], {"strikinglyDressed": 0.4}, {"socialDrive": 0.8}, 0.4, []),
    "noa": (["strikingFeature", "unkempt"], {"restlessPresence": 0.5, "wellGroomed": -0.3}, {"riskTolerance": 0.8, "stabilityNeed": 0.3}, 0.6, ["woman", "man"]),
    "sven": (["memorableVoice", "timeless"], {"strikingFeature": 0.5}, {"socialDrive": 0.75, "stabilityNeed": 0.25}, 0.5, ["woman"]),
    "yasmin": (["strikinglyDressed", "restlessPresence"], {"highEnergy": 0.6}, {"socialDrive": 0.75, "riskTolerance": 0.7}, 0.6, ["man"]),
    "pablo": (["youngFaced", "unremarkablyDressed"], {"strikingFeature": 0.6}, {"riskTolerance": 0.75, "relationshipPriority": 0.7}, 0.5, ["man", "woman"]),
}
