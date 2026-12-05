"""The letters of Ruben, Selin and Fabian, the pen pals the agency offers beside Paulina (pen_pal_letters.py writes them).

Each run follows Paulina's grammar ramp, one step a letter: 1-2 the present, 3 the Perfekt, 4 weil and dass, 5 the
Präteritum, 6 comparisons and relative clauses, 7 the Passiv, 8 the Konjunktiv II, 9 the Plusquamperfekt and nachdem,
10 indirect speech in the Konjunktiv I, 11 the nominal style, 12 everything. Letter 11 is the week the Rathausuhr
stopped, seen from each pen pal's corner of Sternheim, and letter 12 asks the player to meet them there.

A task is (prompt, choices with the right one first, why). "{Liebe Freundin|Lieber Freund}" greets the player by their
sex (game/pen-pals.nyx).
"""

GREETING = "{Liebe Freundin|Lieber Freund}, danke für deine Antwort! Hier ist mein Tag."

RUBEN = {
    "id": "ruben",
    "name": "Ruben",
    "taken": "Ein Brief aus Sternheim. Der Umschlag ist ein bisschen mehlig.",
    "paid": "Du hast Ruben geantwortet. Er wird sich freuen.",
    "mastered": "Jedes Wort aus seinem Brief sitzt. Du freust dich schon auf den nächsten.",
    "keepsake": "All twelve of Ruben's letters, tied with baker's string. They still smell a little of bread.",
    "letters": [
        {
            "page": "Ein Brief für dich! Er kommt aus Sternheim. (A letter for you, from Sternheim.)",
            "reading": [
                "Hallo! Ich heiße Ruben. Ich wohne in Sternheim, in der Altstadt. Ich bin vierundzwanzig Jahre alt.",
                "Ich bin Bäcker. Ich habe einen Sauerteig. Er heißt Gustav, weil mein Opa Gustav heißt. Herzlichen Glückwunsch zum ersten Abzeichen! Schreib mir bald. Dein Ruben",
            ],
            "tasks": [
                ("Wo wohnt Ruben?", ["in Sternheim", "in Nadelstadt", "in Lindenstadt", "am Meer"], "\"Ich wohne in Sternheim, in der Altstadt.\""),
                ("Warum heißt der Sauerteig Gustav?", ["Sein Opa heißt Gustav.", "Er ist alt.", "Er ist groß.", "Er riecht gut."], "\"Er heißt Gustav, weil mein Opa Gustav heißt.\""),
            ],
        },
        {
            "page": "Noch ein Brief von Ruben aus Sternheim.",
            "reading": [
                GREETING,
                "Ich stehe um drei Uhr auf. Von vier bis zwölf backe ich Brot und Brötchen in der Bäckerei von meiner Tante. Am Nachmittag schlafe ich oft. Am Montag ist die Bäckerei zu, dann gehe ich schwimmen.",
                "Glückwunsch zum zweiten Abzeichen! Dein Ruben",
            ],
            "tasks": [
                ("Wann steht Ruben auf?", ["um drei Uhr", "um sieben Uhr", "um zwölf Uhr", "am Nachmittag"], "\"Ich stehe um drei Uhr auf.\""),
                ("Was macht er am Montag?", ["Er geht schwimmen.", "Er backt Brot.", "Er schläft lange.", "Er arbeitet im Café."], "\"Am Montag ist die Bäckerei zu, dann gehe ich schwimmen.\""),
            ],
        },
        {
            "page": "Ruben schreibt wieder. Im Umschlag ist ein bisschen Sand.",
            "reading": [
                "Hallo! Am Wochenende bin ich mit dem Zug ans Meer gefahren. Ich habe ein Fischbrötchen gegessen und bin lange am Strand gelaufen.",
                "Eine Fischerin hat mir ihr Brot gezeigt: Sie backt es mit Meersalz. Ich habe das Rezept aufgeschrieben und es zu Hause gleich gebacken.",
                "Du hast schon drei Abzeichen! Ich bin stolz auf dich. Dein Ruben",
            ],
            "tasks": [
                ("Wie ist Ruben ans Meer gefahren?", ["mit dem Zug", "mit dem Fahrrad", "mit dem Auto", "mit dem Schiff"], "\"Am Wochenende bin ich mit dem Zug ans Meer gefahren.\""),
                ("Was tut die Fischerin in ihr Brot?", ["Meersalz", "Fisch", "Zucker", "Käse"], "\"Sie backt es mit Meersalz.\""),
            ],
        },
        {
            "page": "Ein dicker Brief von Ruben. Er hat etwas Wichtiges zu sagen.",
            "reading": [
                "Ich muss dir etwas erzählen: Ich möchte Bäckermeister werden und eine eigene Bäckerei haben! Ich lerne jeden Abend, weil ich nächstes Jahr die Prüfung machen will.",
                "Meine Tante findet, dass ich noch zu jung bin. Sie sagt, dass eine eigene Bäckerei viel Geld kostet. Aber ich glaube, dass gutes Brot die Leute glücklich macht.",
                "Was ist dein Plan, wenn deine Reise vorbei ist? Dein Ruben",
            ],
            "tasks": [
                ("Was möchte Ruben werden?", ["Bäckermeister", "Koch", "Journalist", "Lehrer"], "\"Ich möchte Bäckermeister werden.\""),
                ("Warum lernt er jeden Abend?", ["Er will nächstes Jahr die Prüfung machen.", "Er hat Angst vor seiner Tante.", "Er kann nicht schlafen.", "Er will an die Universität."], "\"Ich lerne jeden Abend, weil ich nächstes Jahr die Prüfung machen will.\""),
                ("Was findet seine Tante?", ["dass er noch zu jung ist", "dass sein Brot schlecht ist", "dass er umziehen soll", "dass Gustav zu alt ist"], "\"Meine Tante findet, dass ich noch zu jung bin.\""),
            ],
        },
        {
            "page": "Ruben schreibt aus Sternheim, diesmal über seine Familie.",
            "reading": [
                "Gestern räumte ich mit meiner Tante den Keller auf. In einer alten Kiste fanden wir das Backbuch von meinem Urgroßvater.",
                "Er hatte eine Bäckerei in Hammerstadt. Im Winter backte er nachts Brot für die Arbeiter der Schmiede. Wenn das Mehl knapp war, mischte er Kartoffeln in den Teig.",
                "Ich las bis zum Morgen. Jetzt weiß ich, woher Gustav kommt: Der Sauerteig ist über hundert Jahre alt! Viele Grüße nach Hammerstadt! Dein Ruben",
            ],
            "tasks": [
                ("Was fanden Ruben und seine Tante im Keller?", ["ein altes Backbuch", "alte Briefe", "eine Katze", "Geld"], "\"In einer alten Kiste fanden wir das Backbuch von meinem Urgroßvater.\""),
                ("Für wen backte der Urgroßvater nachts?", ["für die Arbeiter der Schmiede", "für den König", "für seine Kinder", "für die Schule"], "\"Im Winter backte er nachts Brot für die Arbeiter der Schmiede.\""),
                ("Wie alt ist Gustav, der Sauerteig?", ["über hundert Jahre", "zwei Jahre", "zehn Jahre", "fünfzig Jahre"], "\"Der Sauerteig ist über hundert Jahre alt!\""),
            ],
        },
        {
            "page": "Ein Brief von Ruben. Er klingt aufgeregt.",
            "reading": [
                "In der Bäckerei, in der ich arbeite, gibt es eine neue Meisterin. Sie heißt Frau Sommerfeld und ist strenger als alle, die ich kenne.",
                "Ihr Brot ist einfacher als unseres, aber es schmeckt besser. Sie sagt, ein Bäcker, der nicht genau misst, backt nur mit Glück.",
                "Morgen darf ich ihr zum ersten Mal helfen. Ob sie mein Brot probiert? Dein Ruben",
            ],
            "tasks": [
                ("Wie ist Frau Sommerfeld?", ["strenger als alle, die Ruben kennt", "netter als seine Tante", "jünger als Ruben", "lauter als die anderen"], "\"Sie ist strenger als alle, die ich kenne.\""),
                ("Wie ist ihr Brot?", ["einfacher, aber es schmeckt besser", "teurer und größer", "süßer als Kuchen", "älter als Gustav"], "\"Ihr Brot ist einfacher als unseres, aber es schmeckt besser.\""),
                ("Was sagt sie über einen Bäcker, der nicht genau misst?", ["Er backt nur mit Glück.", "Er wird reich.", "Er backt das beste Brot.", "Er muss früh aufstehen."], "\"Ein Bäcker, der nicht genau misst, backt nur mit Glück.\""),
            ],
        },
        {
            "page": "Ruben hat Neuigkeiten. Große Neuigkeiten.",
            "reading": [
                "Stell dir vor: Mein Brot wurde von Frau Sommerfeld probiert! Danach wurde ich zum Wettbewerb der jungen Bäcker in Sternheim angemeldet.",
                "Dort wurden von jedem Bäcker fünf Brote gebacken und von einer Jury bewertet. Mein Sauerteigbrot mit Meersalz wurde als letztes probiert.",
                "Jetzt muss ich warten. Die Gewinner werden nächste Woche bekannt gegeben. Drück mir die Daumen! Dein Ruben",
            ],
            "tasks": [
                ("Wer hat Rubens Brot probiert?", ["Frau Sommerfeld", "seine Tante", "sein Opa", "ein Kunde"], "\"Mein Brot wurde von Frau Sommerfeld probiert!\""),
                ("Wozu wurde Ruben angemeldet?", ["zum Wettbewerb der jungen Bäcker", "zu einer Prüfung in der Schule", "zu einem Kochkurs", "zu einer Reise"], "\"Danach wurde ich zum Wettbewerb der jungen Bäcker in Sternheim angemeldet.\""),
                ("Wann werden die Gewinner bekannt gegeben?", ["nächste Woche", "heute Abend", "morgen früh", "nächstes Jahr"], "\"Die Gewinner werden nächste Woche bekannt gegeben.\""),
            ],
        },
        {
            "page": "Ruben wartet nicht mehr. Sein Brief ist voller Träume.",
            "reading": [
                "Ich bin Zweiter geworden! Frau Sommerfeld sagt, nächstes Jahr könnte ich gewinnen. Wenn ich eine eigene Bäckerei hätte, würde ich jeden Morgen frisches Brot auf den Markt bringen.",
                "Wenn ich mehr Geld hätte, würde ich sogar ein kleines Café daneben aufmachen. Meine Tante sagt, Träume kosten nichts, nur Schlaf.",
                "Und du? Wenn du einen Laden hättest, was würdest du verkaufen? Ich wäre gern so mutig wie du. Dein Ruben",
            ],
            "tasks": [
                ("Welchen Platz hat Ruben gemacht?", ["den zweiten", "den ersten", "den letzten", "den dritten"], "\"Ich bin Zweiter geworden!\""),
                ("Was würde er mit einer eigenen Bäckerei tun?", ["jeden Morgen frisches Brot auf den Markt bringen", "nur Kuchen backen", "nachts schlafen", "weniger arbeiten"], "\"Wenn ich eine eigene Bäckerei hätte, würde ich jeden Morgen frisches Brot auf den Markt bringen.\""),
                ("Was würde er mit mehr Geld aufmachen?", ["ein kleines Café", "eine Schule", "ein Theater", "ein Hotel"], "\"Wenn ich mehr Geld hätte, würde ich sogar ein kleines Café daneben aufmachen.\""),
            ],
        },
        {
            "page": "Ein Brief mit einem Stempel: Bäckerinnung Sternheim!",
            "reading": [
                "Ich habe es geschafft! Seit gestern bin ich Bäckermeister. Am Morgen der Prüfung war ich so nervös, dass ich vergessen hatte, den Ofen vorzuheizen.",
                "Nachdem ich meinen Fehler bemerkt hatte, fing ich einfach noch einmal an. Die Prüferin hatte alles gesehen, aber sie sagte nichts.",
                "Am Ende probierte sie mein Brot und schrieb nur ein Wort auf: \"Geduldig.\" Das ist mehr als ein Lob. Dein Ruben",
            ],
            "tasks": [
                ("Was ist Ruben seit gestern?", ["Bäckermeister", "Lehrling", "Prüfer", "Koch"], "\"Seit gestern bin ich Bäckermeister.\""),
                ("Was hatte er am Morgen der Prüfung vergessen?", ["den Ofen vorzuheizen", "seinen Ausweis", "den Sauerteig", "seine Schürze"], "\"...dass ich vergessen hatte, den Ofen vorzuheizen.\""),
                ("Was schrieb die Prüferin auf?", ["\"Geduldig.\"", "\"Zu salzig.\"", "\"Sehr gut.\"", "\"Noch einmal.\""], "\"...und schrieb nur ein Wort auf: Geduldig.\""),
            ],
        },
        {
            "page": "Ruben schreibt, diesmal mit einer Speisekarte im Umschlag.",
            "reading": [
                "Frau Sommerfeld sagt, eine Bäckerei lebe nicht vom Brot, sondern von den Menschen, die jeden Morgen wiederkämen. Sie meint auch, man dürfe nie mehr versprechen, als man backen könne.",
                "Ich habe einen kleinen Laden in der Gerbergasse gefunden. Die Bank meinte, mein Plan sei gut, aber zu teuer. Ich müsse noch sparen.",
                "Dann hat ein Verleger, der jeden Morgen bei uns Brötchen kauft, gesagt, er habe ein Kochbuch im Kopf und dafür brauche er einen Bäcker. Ich ahne, dass ich diesen Sommer wenig schlafen werde. Dein Ruben",
            ],
            "tasks": [
                ("Wovon lebt eine Bäckerei, sagt Frau Sommerfeld?", ["von den Menschen, die wiederkommen", "vom Brot", "vom Geld der Bank", "von der Werbung"], "\"...eine Bäckerei lebe nicht vom Brot, sondern von den Menschen, die jeden Morgen wiederkämen.\""),
                ("Was hat die Bank über Rubens Plan gesagt?", ["Er sei gut, aber zu teuer.", "Er sei schlecht.", "Er sei billig.", "Er sei schon fertig."], "\"Die Bank meinte, mein Plan sei gut, aber zu teuer.\""),
                ("Wer möchte ein Kochbuch machen?", ["ein Verleger, der jeden Morgen Brötchen kauft", "Frau Sommerfeld", "Rubens Tante", "die Bank"], "\"...ein Verleger, der jeden Morgen bei uns Brötchen kauft...\""),
                ("Was ahnt Ruben?", ["dass er diesen Sommer wenig schlafen wird", "dass er reich wird", "dass die Bank Nein sagt", "dass Gustav krank ist"], "\"Ich ahne, dass ich diesen Sommer wenig schlafen werde.\""),
            ],
        },
        {
            "page": "Ein langer Brief von Ruben. Die ganze Stadt redet über die Uhr.",
            "reading": [
                "Kaum zu glauben: Am Tag des Stillstands der Rathausuhr standen die Leute schon vor sechs Uhr vor unserer Tür. Ohne die Uhr wusste niemand, wann der Markt beginnt, also kamen alle zu früh.",
                "Nach kurzer Absprache mit Frau Sommerfeld verkauften wir den ganzen Morgen Kaffee und Brötchen zum halben Preis. Am Ende des Tages war jedes Blech leer, und der Fall der Uhr war in aller Munde.",
                "Seit der Aufklärung des Falls bestellt das Rathaus jeden Freitag Brot bei uns. Das Kochbuch ist fast fertig. Dein Ruben",
            ],
            "tasks": [
                ("Warum kamen die Leute zu früh?", ["Ohne die Uhr wusste niemand, wann der Markt beginnt.", "Die Brötchen waren umsonst.", "Die Bäckerei hatte Geburtstag.", "Es regnete."], "\"Ohne die Uhr wusste niemand, wann der Markt beginnt, also kamen alle zu früh.\""),
                ("Was verkauften sie zum halben Preis?", ["Kaffee und Brötchen", "Kuchen und Tee", "Kochbücher", "Uhren"], "\"...verkauften wir den ganzen Morgen Kaffee und Brötchen zum halben Preis.\""),
                ("Was bestellt das Rathaus jetzt?", ["jeden Freitag Brot", "eine neue Uhr", "ein Kochbuch", "jeden Tag Kuchen"], "\"Seit der Aufklärung des Falls bestellt das Rathaus jeden Freitag Brot bei uns.\""),
            ],
        },
        {
            "page": "Der letzte Brief von Ruben, mit einer Einladung zur Eröffnung.",
            "reading": [
                "Du hast alle zwölf Abzeichen! Als ich dir den ersten Brief schrieb, war das Papier voller Mehl, und ich hätte nie gedacht, dass wir uns so viele Briefe schreiben würden.",
                "Nächsten Samstag eröffne ich meine eigene Bäckerei in der Gerbergasse. Sie heißt \"Gustavs Ofen\", nach dem Sauerteig, der mich mein ganzes Leben begleitet hat.",
                "Komm bitte zur Eröffnung! Das erste Brot aus dem Ofen ist für dich, und ich backe es mit dem Meersalz aus meinem dritten Brief. Dein Ruben",
            ],
            "tasks": [
                ("Was eröffnet Ruben nächsten Samstag?", ["seine eigene Bäckerei", "ein Café am Meer", "eine Backschule", "ein Restaurant"], "\"Nächsten Samstag eröffne ich meine eigene Bäckerei in der Gerbergasse.\""),
                ("Wie heißt sie?", ["\"Gustavs Ofen\"", "\"Rubens Brot\"", "\"Mehl und Salz\"", "\"Die Altstadt\""], "\"Sie heißt Gustavs Ofen.\""),
                ("Wonach ist sie benannt?", ["nach dem Sauerteig", "nach seiner Tante", "nach der Straße", "nach Frau Sommerfeld"], "\"...nach dem Sauerteig, der mich mein ganzes Leben begleitet hat.\""),
                ("Was ist an dem ersten Brot besonders?", ["Es ist für dich, mit dem Meersalz aus seinem dritten Brief.", "Es ist ganz süß.", "Es ist das größte Brot der Stadt.", "Frau Sommerfeld hat es gebacken."], "\"Das erste Brot aus dem Ofen ist für dich, und ich backe es mit dem Meersalz aus meinem dritten Brief.\""),
            ],
        },
    ],
}

SELIN = {
    "id": "selin",
    "name": "Selin",
    "taken": "Ein Brief aus Sternheim, auf Notenpapier geschrieben.",
    "paid": "Du hast Selin geantwortet. Sie wird sich freuen.",
    "mastered": "Jedes Wort aus ihrem Brief sitzt. Du freust dich schon auf den nächsten.",
    "keepsake": "All twelve of Selin's letters on music paper, tied with a cello string.",
    "letters": [
        {
            "page": "Ein Brief für dich! Er kommt aus Sternheim. (A letter for you, from Sternheim.)",
            "reading": [
                "Hallo! Ich heiße Selin. Ich wohne in Sternheim, am Fluss. Ich bin achtundzwanzig Jahre alt.",
                "Ich spiele Cello. Mein Cello heißt Hummel, weil es so tief brummt. Herzlichen Glückwunsch zum ersten Abzeichen! Schreib mir bald. Deine Selin",
            ],
            "tasks": [
                ("Wo wohnt Selin?", ["in Sternheim", "in Nadelstadt", "in Lindenstadt", "am Meer"], "\"Ich wohne in Sternheim, am Fluss.\""),
                ("Warum heißt das Cello Hummel?", ["Es brummt so tief.", "Es ist gelb.", "Es ist klein.", "Es ist alt."], "\"Mein Cello heißt Hummel, weil es so tief brummt.\""),
            ],
        },
        {
            "page": "Noch ein Brief von Selin aus Sternheim.",
            "reading": [
                GREETING,
                "Am Vormittag gebe ich Cellounterricht für Kinder. Am Mittag esse ich bei meiner Oma, sie kocht immer zu viel. Am Abend spiele ich oft in der U-Bahn-Station am Markt. Am Sonntag übe ich nie.",
                "Glückwunsch zum zweiten Abzeichen! Deine Selin",
            ],
            "tasks": [
                ("Wo isst Selin am Mittag?", ["bei ihrer Oma", "im Café", "in der Schule", "in der U-Bahn"], "\"Am Mittag esse ich bei meiner Oma.\""),
                ("Wann übt sie nie?", ["am Sonntag", "am Abend", "am Vormittag", "am Montag"], "\"Am Sonntag übe ich nie.\""),
            ],
        },
        {
            "page": "Selin schreibt wieder. Ihr Brief riecht ein bisschen nach Meer.",
            "reading": [
                "Hallo! Am Wochenende bin ich mit meiner Oma ans Meer gefahren. Wir haben Fischbrötchen gegessen und sind am Hafen spazieren gegangen.",
                "Am Abend hat ein alter Seemann Akkordeon gespielt. Ich habe mein Cello ausgepackt, und wir haben zusammen gespielt, bis es dunkel war.",
                "Du hast schon drei Abzeichen! Ich bin stolz auf dich. Deine Selin",
            ],
            "tasks": [
                ("Mit wem ist Selin ans Meer gefahren?", ["mit ihrer Oma", "mit ihrer Mutter", "allein", "mit einem Freund"], "\"Am Wochenende bin ich mit meiner Oma ans Meer gefahren.\""),
                ("Was hat der Seemann gespielt?", ["Akkordeon", "Gitarre", "Cello", "Klavier"], "\"Am Abend hat ein alter Seemann Akkordeon gespielt.\""),
            ],
        },
        {
            "page": "Ein dicker Brief von Selin. Sie hat etwas Wichtiges zu sagen.",
            "reading": [
                "Ich muss dir etwas erzählen: Im Frühling spiele ich beim Sternheimer Orchester vor! Ich übe jeden Tag sechs Stunden, weil nur eine Stelle frei ist.",
                "Mein Vater findet, dass Musik kein richtiger Beruf ist. Er möchte, dass ich Lehrerin werde. Aber ich glaube, dass man nur einmal jung ist.",
                "Was ist dein Traum, wenn deine Reise vorbei ist? Deine Selin",
            ],
            "tasks": [
                ("Wo spielt Selin im Frühling vor?", ["beim Sternheimer Orchester", "in einer Schule", "im Fernsehen", "bei ihrer Oma"], "\"Im Frühling spiele ich beim Sternheimer Orchester vor!\""),
                ("Warum übt sie so viel?", ["Nur eine Stelle ist frei.", "Ihr Vater will es.", "Sie hat Angst vor der Bühne.", "Das Cello ist neu."], "\"Ich übe jeden Tag sechs Stunden, weil nur eine Stelle frei ist.\""),
                ("Was möchte ihr Vater?", ["dass sie Lehrerin wird", "dass sie mehr übt", "dass sie umzieht", "dass sie Ärztin wird"], "\"Er möchte, dass ich Lehrerin werde.\""),
            ],
        },
        {
            "page": "Selin schreibt aus Sternheim, diesmal über ihre Familie.",
            "reading": [
                "Gestern erzählte mir meine Oma zum ersten Mal, wie sie nach Sternheim kam. Sie war neunzehn und sprach kein Wort Deutsch.",
                "Zuerst arbeitete sie in einer Fabrik in Hammerstadt. Abends lernte sie Deutsch mit einem Wörterbuch, und am Wochenende sang sie für die anderen Frauen alte Lieder aus ihrem Dorf.",
                "Ich hörte die ganze Nacht zu. Jetzt weiß ich, woher meine Musik kommt. Viele Grüße nach Hammerstadt! Deine Selin",
            ],
            "tasks": [
                ("Wie alt war die Oma, als sie nach Sternheim kam?", ["neunzehn", "neun", "dreißig", "achtundzwanzig"], "\"Sie war neunzehn und sprach kein Wort Deutsch.\""),
                ("Wie lernte sie Deutsch?", ["abends mit einem Wörterbuch", "in einer Schule", "mit dem Radio", "von ihrem Chef"], "\"Abends lernte sie Deutsch mit einem Wörterbuch.\""),
                ("Was tat sie am Wochenende?", ["Sie sang alte Lieder.", "Sie arbeitete in der Fabrik.", "Sie spielte Cello.", "Sie schrieb Briefe."], "\"...am Wochenende sang sie für die anderen Frauen alte Lieder aus ihrem Dorf.\""),
            ],
        },
        {
            "page": "Ein Brief von Selin. Sie klingt aufgeregt.",
            "reading": [
                "Die Lehrerin, bei der ich jetzt Unterricht nehme, heißt Frau Ferrante. Sie ist strenger als alle Lehrer, die ich je hatte.",
                "Sie spielt leiser als die anderen, aber man hört jeden Ton deutlicher. Sie sagt, eine Musikerin, die nur schnell spielt, versteckt sich.",
                "Nächste Woche darf ich ihr das Stück für das Vorspiel zeigen. Ob es ihr gefällt? Deine Selin",
            ],
            "tasks": [
                ("Wie ist Frau Ferrante?", ["strenger als alle Lehrer, die Selin hatte", "netter als ihre Oma", "lauter als das Orchester", "jünger als Selin"], "\"Sie ist strenger als alle Lehrer, die ich je hatte.\""),
                ("Wie spielt Frau Ferrante?", ["leiser, aber man hört jeden Ton deutlicher", "schneller als alle", "nur am Sonntag", "nur in der U-Bahn"], "\"Sie spielt leiser als die anderen, aber man hört jeden Ton deutlicher.\""),
                ("Was sagt sie über eine Musikerin, die nur schnell spielt?", ["Sie versteckt sich.", "Sie gewinnt immer.", "Sie übt zu viel.", "Sie ist mutig."], "\"Eine Musikerin, die nur schnell spielt, versteckt sich.\""),
            ],
        },
        {
            "page": "Selin hat Neuigkeiten. Große Neuigkeiten.",
            "reading": [
                "Stell dir vor: Ich wurde zum Vorspiel eingeladen! Es wurde in einem großen, leeren Saal gehalten.",
                "Ich wurde hinter einem Vorhang angehört, damit niemand sieht, wer spielt. Nur meine Musik wurde bewertet, nicht mein Name.",
                "Jetzt muss ich warten. Die Entscheidung wird nächste Woche getroffen. Drück mir die Daumen! Deine Selin",
            ],
            "tasks": [
                ("Wo wurde das Vorspiel gehalten?", ["in einem großen, leeren Saal", "in der U-Bahn", "bei ihrer Oma", "am Hafen"], "\"Es wurde in einem großen, leeren Saal gehalten.\""),
                ("Warum spielte Selin hinter einem Vorhang?", ["damit niemand sieht, wer spielt", "weil sie Angst hatte", "weil der Saal zu hell war", "weil die Jury schlief"], "\"Ich wurde hinter einem Vorhang angehört, damit niemand sieht, wer spielt.\""),
                ("Wann wird entschieden?", ["nächste Woche", "heute", "nächstes Jahr", "morgen"], "\"Die Entscheidung wird nächste Woche getroffen.\""),
            ],
        },
        {
            "page": "Selin wartet noch. Ihr Brief ist voller Träume.",
            "reading": [
                "Ich habe die Stelle noch nicht, aber ich bin in der zweiten Runde. Wenn ich die Stelle bekäme, würde ich zuerst meiner Oma eine Karte für die erste Reihe schenken.",
                "Wenn ich mehr Mut hätte, würde ich sogar mit meinem Vater darüber reden. Frau Ferrante sagt, Mut kann man üben wie eine Tonleiter.",
                "Und du? Wenn du ein Instrument spielen könntest, welches wäre es? Ich wäre gern so frei wie du. Deine Selin",
            ],
            "tasks": [
                ("Was würde Selin zuerst tun, wenn sie die Stelle bekäme?", ["ihrer Oma eine Karte für die erste Reihe schenken", "ein neues Cello kaufen", "nach Hause fahren", "eine Reise machen"], "\"...würde ich zuerst meiner Oma eine Karte für die erste Reihe schenken.\""),
                ("Mit wem würde sie mit mehr Mut reden?", ["mit ihrem Vater", "mit Frau Ferrante", "mit der Jury", "mit ihrer Oma"], "\"Wenn ich mehr Mut hätte, würde ich sogar mit meinem Vater darüber reden.\""),
                ("Was kann man üben wie eine Tonleiter?", ["Mut", "Geduld", "Deutsch", "Kochen"], "\"Mut kann man üben wie eine Tonleiter.\""),
            ],
        },
        {
            "page": "Ein Brief auf Papier des Sternheimer Orchesters!",
            "reading": [
                "Ich habe es geschafft! Seit Montag spiele ich im Sternheimer Orchester. Bei der ersten Probe war ich so nervös, dass ich meine Noten zu Hause vergessen hatte.",
                "Nachdem der Dirigent es bemerkt hatte, schob mir der alte Cellist neben mir wortlos seine Noten hinüber. Wir spielten den ganzen Abend aus einem Heft.",
                "Nach der Probe sagte er nur: \"Schöner Ton.\" Das ist mehr als ein Lob. Deine Selin",
            ],
            "tasks": [
                ("Wo spielt Selin seit Montag?", ["im Sternheimer Orchester", "in der U-Bahn", "in einer Schule", "im Theater"], "\"Seit Montag spiele ich im Sternheimer Orchester.\""),
                ("Was hatte sie bei der ersten Probe vergessen?", ["ihre Noten", "ihr Cello", "ihren Ausweis", "die Uhrzeit"], "\"...dass ich meine Noten zu Hause vergessen hatte.\""),
                ("Wer half ihr?", ["der alte Cellist neben ihr", "der Dirigent", "Frau Ferrante", "ihre Oma"], "\"...schob mir der alte Cellist neben mir wortlos seine Noten hinüber.\""),
            ],
        },
        {
            "page": "Selin schreibt, diesmal mit einem Zeitungsausschnitt im Umschlag.",
            "reading": [
                "Der Dirigent sagt, ein Orchester sei wie eine Stadt: Jeder habe seine eigene Straße, aber alle müssten zur selben Zeit ankommen. Er meint auch, man dürfe nie lauter spielen, als man zuhören könne.",
                "Letzte Woche hat die Zeitung über unser Konzert geschrieben. Der Kritiker meinte, die Celli seien zu vorsichtig gewesen, aber das Solo am Ende habe ihn berührt.",
                "Das Solo war meins. Mein Vater hat den Artikel ausgeschnitten und an den Kühlschrank geklebt. Ich ahne, dass er stolz ist, auch wenn er es nicht sagt. Deine Selin",
            ],
            "tasks": [
                ("Womit vergleicht der Dirigent ein Orchester?", ["mit einer Stadt", "mit einem Fluss", "mit einer Familie", "mit einem Zug"], "\"...ein Orchester sei wie eine Stadt.\""),
                ("Was meinte der Kritiker über die Celli?", ["Sie seien zu vorsichtig gewesen.", "Sie seien zu laut gewesen.", "Sie seien perfekt gewesen.", "Sie seien zu spät gekommen."], "\"Der Kritiker meinte, die Celli seien zu vorsichtig gewesen.\""),
                ("Wer hat das Solo gespielt?", ["Selin", "der alte Cellist", "der Dirigent", "Frau Ferrante"], "\"Das Solo war meins.\""),
                ("Was hat ihr Vater mit dem Artikel gemacht?", ["Er hat ihn an den Kühlschrank geklebt.", "Er hat ihn weggeworfen.", "Er hat ihn der Oma vorgelesen.", "Er hat ihn nicht gelesen."], "\"Mein Vater hat den Artikel ausgeschnitten und an den Kühlschrank geklebt.\""),
            ],
        },
        {
            "page": "Ein langer Brief von Selin. Die ganze Stadt redet über die Uhr.",
            "reading": [
                "Kaum zu glauben: Wegen des Stillstands der Rathausuhr fiel das Glockenspiel zum Stadtfest aus, und ausgerechnet unser Orchester sollte es ersetzen.",
                "Nach kurzer Absprache mit dem Dirigenten spielten wir zu jeder vollen Stunde auf dem Rathausplatz, jedes Mal ein anderes Lied. Bei Einbruch der Dunkelheit sang der ganze Platz mit.",
                "Seit der Aufklärung des Falls läuft die Uhr wieder, aber die Stadt möchte, dass wir jedes Jahr spielen. Meine Oma stand ganz vorne. Deine Selin",
            ],
            "tasks": [
                ("Was fiel wegen der stehenden Uhr aus?", ["das Glockenspiel zum Stadtfest", "das Konzert im Saal", "der Markt", "die Probe"], "\"Wegen des Stillstands der Rathausuhr fiel das Glockenspiel zum Stadtfest aus.\""),
                ("Wann spielte das Orchester?", ["zu jeder vollen Stunde", "nur am Morgen", "um Mitternacht", "einmal am Tag"], "\"...spielten wir zu jeder vollen Stunde auf dem Rathausplatz.\""),
                ("Was möchte die Stadt jetzt?", ["dass das Orchester jedes Jahr spielt", "eine neue Uhr ohne Glocken", "ein Konzert in der U-Bahn", "dass Selin im Rathaus arbeitet"], "\"...die Stadt möchte, dass wir jedes Jahr spielen.\""),
            ],
        },
        {
            "page": "Der letzte Brief von Selin, mit einer Konzertkarte.",
            "reading": [
                "Du hast alle zwölf Abzeichen! Als ich dir den ersten Brief schrieb, spielte ich noch in der U-Bahn, und ich hätte nie gedacht, dass wir uns so viele Briefe schreiben würden.",
                "Nächsten Monat gebe ich mein erstes Solokonzert im Konzerthaus von Sternheim. Ich spiele das Stück, mit dem ich damals hinter dem Vorhang vorgespielt habe.",
                "Eine Karte für die erste Reihe ist für dich, gleich neben meiner Oma. Sie hat versprochen, dir vorher Tee zu kochen, und zwar zu viel. Deine Selin",
            ],
            "tasks": [
                ("Wo spielte Selin, als sie den ersten Brief schrieb?", ["in der U-Bahn", "im Konzerthaus", "im Orchester", "am Hafen"], "\"Als ich dir den ersten Brief schrieb, spielte ich noch in der U-Bahn.\""),
                ("Was gibt sie nächsten Monat?", ["ihr erstes Solokonzert", "Unterricht für Kinder", "ein Konzert in der U-Bahn", "ein Vorspiel"], "\"Nächsten Monat gebe ich mein erstes Solokonzert im Konzerthaus von Sternheim.\""),
                ("Welches Stück spielt sie?", ["das Stück von ihrem Vorspiel", "ein Lied ihrer Oma", "ein neues Stück", "das Glockenspiel"], "\"Ich spiele das Stück, mit dem ich damals hinter dem Vorhang vorgespielt habe.\""),
                ("Neben wem sitzt du?", ["neben ihrer Oma", "neben ihrem Vater", "neben dem Dirigenten", "neben Frau Ferrante"], "\"Eine Karte für die erste Reihe ist für dich, gleich neben meiner Oma.\""),
            ],
        },
    ],
}

FABIAN = {
    "id": "fabian",
    "name": "Fabian",
    "taken": "Ein Brief aus Sternheim. Der Umschlag riecht nach Holz.",
    "paid": "Du hast Fabian geantwortet. Er wird sich freuen.",
    "mastered": "Jedes Wort aus seinem Brief sitzt. Du freust dich schon auf den nächsten.",
    "keepsake": "All twelve of Fabian's letters, kept in a little box he made from the crooked house's old floorboards.",
    "letters": [
        {
            "page": "Ein Brief für dich! Er kommt aus Sternheim. (A letter for you, from Sternheim.)",
            "reading": [
                "Hallo! Ich heiße Fabian. Ich wohne in Sternheim, in einem alten Haus. Ich bin vierunddreißig Jahre alt.",
                "Ich habe einen Hund. Er heißt Hobel, weil er gern Holz kaut. Herzlichen Glückwunsch zum ersten Abzeichen! Schreib mir bald. Dein Fabian",
            ],
            "tasks": [
                ("Wo wohnt Fabian?", ["in Sternheim", "in Nadelstadt", "in Lindenstadt", "am Meer"], "\"Ich wohne in Sternheim, in einem alten Haus.\""),
                ("Warum heißt der Hund Hobel?", ["Er kaut gern Holz.", "Er ist klein.", "Er schläft viel.", "Er ist alt."], "\"Er heißt Hobel, weil er gern Holz kaut.\""),
            ],
        },
        {
            "page": "Noch ein Brief von Fabian aus Sternheim.",
            "reading": [
                GREETING,
                "Um sechs Uhr gehe ich mit Hobel spazieren. Von sieben bis vier arbeite ich als Tischler, oft in alten Häusern. Am Abend lese ich manchmal Bücher über Häuser. Am Samstag gehe ich immer auf den Flohmarkt.",
                "Glückwunsch zum zweiten Abzeichen! Dein Fabian",
            ],
            "tasks": [
                ("Was ist Fabian von Beruf?", ["Tischler", "Bäcker", "Lehrer", "Arzt"], "\"Von sieben bis vier arbeite ich als Tischler.\""),
                ("Wohin geht er am Samstag?", ["auf den Flohmarkt", "ins Kino", "zur Arbeit", "ins Café"], "\"Am Samstag gehe ich immer auf den Flohmarkt.\""),
            ],
        },
        {
            "page": "Fabian schreibt wieder. Sein Brief riecht ein bisschen nach Meer.",
            "reading": [
                "Hallo! Am Wochenende bin ich mit Hobel an die Nordsee gefahren. Wir sind am Strand gelaufen, und ich habe ein Fischbrötchen gegessen. Hobel hat es auch probiert.",
                "Im Hafen habe ich einen alten Bootsbauer getroffen. Er hat mir gezeigt, wie man Holz biegt, ohne dass es bricht.",
                "Du hast schon drei Abzeichen! Ich bin stolz auf dich. Dein Fabian",
            ],
            "tasks": [
                ("Wohin ist Fabian gefahren?", ["an die Nordsee", "in die Berge", "nach Portugal", "nach Hammerstadt"], "\"Am Wochenende bin ich mit Hobel an die Nordsee gefahren.\""),
                ("Was hat ihm der Bootsbauer gezeigt?", ["wie man Holz biegt", "wie man fischt", "wie man ein Haus baut", "wie man segelt"], "\"Er hat mir gezeigt, wie man Holz biegt, ohne dass es bricht.\""),
            ],
        },
        {
            "page": "Ein dicker Brief von Fabian. Er hat etwas Wichtiges zu sagen.",
            "reading": [
                "Ich muss dir etwas erzählen: In der Brunnengasse steht ein altes Haus, das ganz schief ist. Die Stadt will es abreißen, weil es zu alt ist.",
                "Meine Firma sagt, dass sich die Arbeit nicht lohnt. Aber ich glaube, dass man ein Haus retten kann, wenn man Geduld hat. Ich möchte es reparieren, auch wenn ich es allein machen muss.",
                "Was möchtest du bauen, wenn deine Reise vorbei ist? Dein Fabian",
            ],
            "tasks": [
                ("Was will die Stadt mit dem schiefen Haus machen?", ["es abreißen", "es verkaufen", "es streichen", "es reparieren"], "\"Die Stadt will es abreißen, weil es zu alt ist.\""),
                ("Was sagt seine Firma?", ["dass sich die Arbeit nicht lohnt", "dass das Haus schön ist", "dass er mehr Geld bekommt", "dass er Urlaub braucht"], "\"Meine Firma sagt, dass sich die Arbeit nicht lohnt.\""),
                ("Was glaubt Fabian?", ["dass man ein Haus mit Geduld retten kann", "dass das Haus zu alt ist", "dass er umziehen muss", "dass die Stadt recht hat"], "\"Aber ich glaube, dass man ein Haus retten kann, wenn man Geduld hat.\""),
            ],
        },
        {
            "page": "Fabian schreibt aus Sternheim, diesmal über ein altes Haus.",
            "reading": [
                "Gestern fand ich im Archiv der Stadt alte Pläne vom schiefen Haus. Ein Tischler baute es im Jahr 1790 für seine Familie.",
                "Damals stand es direkt am Bach. Der Boden war weich, und so neigte sich das Haus jedes Jahr ein bisschen mehr. Trotzdem wohnten dort sechs Generationen.",
                "Ich las die ganze Nacht. Jetzt weiß ich, warum es schief ist, und dass ich nicht der erste Tischler bin, der es liebt. Viele Grüße nach Hammerstadt! Dein Fabian",
            ],
            "tasks": [
                ("Wann baute der Tischler das Haus?", ["1790", "1848", "1920", "1990"], "\"Ein Tischler baute es im Jahr 1790 für seine Familie.\""),
                ("Warum neigte sich das Haus?", ["Der Boden war weich.", "Es war zu groß.", "Es gab einen Sturm.", "Das Holz war schlecht."], "\"Der Boden war weich, und so neigte sich das Haus jedes Jahr ein bisschen mehr.\""),
                ("Wie viele Generationen wohnten dort?", ["sechs", "zwei", "zehn", "eine"], "\"Trotzdem wohnten dort sechs Generationen.\""),
            ],
        },
        {
            "page": "Ein Brief von Fabian. Er klingt aufgeregt.",
            "reading": [
                "Die Architektin, die das schiefe Haus prüfen soll, heißt Frau Lindqvist. Sie ist ruhiger als alle Leute, die ich in Ämtern kenne.",
                "Ihre Berichte sind kürzer als die der anderen, aber man versteht sie besser. Sie sagt, ein Haus, das seit zweihundert Jahren steht, ist klüger als jeder Plan.",
                "Morgen kommt sie mit ihrem Messgerät. Ob sie mir glaubt? Dein Fabian",
            ],
            "tasks": [
                ("Wer prüft das Haus?", ["die Architektin Frau Lindqvist", "seine Firma", "der Bürgermeister", "ein Bootsbauer"], "\"Die Architektin, die das schiefe Haus prüfen soll, heißt Frau Lindqvist.\""),
                ("Wie sind ihre Berichte?", ["kürzer, aber man versteht sie besser", "länger als die anderen", "sehr schwer", "immer falsch"], "\"Ihre Berichte sind kürzer als die der anderen, aber man versteht sie besser.\""),
                ("Was ist klüger als jeder Plan, sagt Frau Lindqvist?", ["ein Haus, das seit zweihundert Jahren steht", "ein guter Tischler", "ein neues Haus", "ein Messgerät"], "\"Ein Haus, das seit zweihundert Jahren steht, ist klüger als jeder Plan.\""),
            ],
        },
        {
            "page": "Fabian hat Neuigkeiten. Große Neuigkeiten.",
            "reading": [
                "Stell dir vor: Das Haus wurde von Frau Lindqvist geprüft! Es wurde gemessen, fotografiert und Balken für Balken untersucht.",
                "Danach wurde mein Plan im Rathaus vorgestellt. Ich wurde gefragt, warum ich das Haus retten will. Ich habe von den sechs Generationen erzählt.",
                "Jetzt muss ich warten. Die Entscheidung wird nächste Woche getroffen. Drück mir die Daumen! Dein Fabian",
            ],
            "tasks": [
                ("Wer hat das Haus geprüft?", ["Frau Lindqvist", "Fabians Firma", "der Bürgermeister", "ein Bootsbauer"], "\"Das Haus wurde von Frau Lindqvist geprüft!\""),
                ("Wo wurde sein Plan vorgestellt?", ["im Rathaus", "in der Zeitung", "im Archiv", "auf dem Flohmarkt"], "\"Danach wurde mein Plan im Rathaus vorgestellt.\""),
                ("Wovon hat Fabian erzählt?", ["von den sechs Generationen", "von seinem Hund", "von der Nordsee", "von seiner Firma"], "\"Ich habe von den sechs Generationen erzählt.\""),
            ],
        },
        {
            "page": "Fabian wartet noch. Sein Brief ist voller Träume.",
            "reading": [
                "Ich habe die Erlaubnis noch nicht, aber ich träume schon davon. Wenn ich das Haus retten dürfte, würde ich zuerst neue Balken unter das Haus setzen.",
                "Wenn ich mehr Geld hätte, würde ich meine eigene Werkstatt im Erdgeschoss aufmachen. Frau Lindqvist sagt, Geld findet sich, wenn die Arbeit gut ist.",
                "Und du? Wenn du ein Haus hättest, wie sähe es aus? Ich wäre gern so frei wie du. Dein Fabian",
            ],
            "tasks": [
                ("Was würde Fabian zuerst tun?", ["neue Balken unter das Haus setzen", "das Haus streichen", "einen Garten anlegen", "Hobel waschen"], "\"...würde ich zuerst neue Balken unter das Haus setzen.\""),
                ("Was würde er mit mehr Geld aufmachen?", ["seine eigene Werkstatt", "ein Café", "einen Laden", "eine Schule"], "\"Wenn ich mehr Geld hätte, würde ich meine eigene Werkstatt im Erdgeschoss aufmachen.\""),
                ("Was findet sich, sagt Frau Lindqvist?", ["Geld, wenn die Arbeit gut ist", "ein neues Haus", "Zeit für alles", "ein Käufer"], "\"Geld findet sich, wenn die Arbeit gut ist.\""),
            ],
        },
        {
            "page": "Ein Brief auf Papier mit einem neuen Namen: Werkstatt Fabian!",
            "reading": [
                "Ich habe es geschafft! Seit Montag habe ich meine eigene Werkstatt, und das schiefe Haus darf bleiben. Am ersten Tag war ich so aufgeregt, dass ich den Schlüssel in der alten Firma vergessen hatte.",
                "Nachdem ich durch das Fenster geklettert war, fand ich auf dem Dachboden einen Zettel. Der erste Tischler hatte ihn 1790 dort versteckt: \"Wer dieses Haus repariert, soll es lieben.\"",
                "Am Abend las Frau Lindqvist den Zettel und sagte: \"Dann sind Sie hier richtig.\" Das ist mehr als ein Lob. Dein Fabian",
            ],
            "tasks": [
                ("Was hat Fabian seit Montag?", ["seine eigene Werkstatt", "einen neuen Hund", "eine neue Firma", "ein Auto"], "\"Seit Montag habe ich meine eigene Werkstatt.\""),
                ("Was hatte er am ersten Tag vergessen?", ["den Schlüssel", "seine Werkzeuge", "den Plan", "Hobel"], "\"...dass ich den Schlüssel in der alten Firma vergessen hatte.\""),
                ("Wer hatte den Zettel versteckt?", ["der erste Tischler", "Frau Lindqvist", "seine Firma", "sein Vater"], "\"Der erste Tischler hatte ihn 1790 dort versteckt.\""),
            ],
        },
        {
            "page": "Fabian schreibt, diesmal mit einer Zeichnung im Umschlag.",
            "reading": [
                "Frau Lindqvist sagt, ein altes Haus erzähle seine Geschichte nur dem, der langsam arbeite. Sie meint auch, man dürfe nie mehr wegnehmen, als man ersetzen könne.",
                "Ein Verleger hat von dem Haus gehört. Er meinte, die Geschichte sei so schön, dass er ein Buch darüber veröffentlichen wolle.",
                "Ich habe zuerst Nein gesagt, weil ich kein Schriftsteller bin. Er sagte, das sei keineswegs nötig, ich solle einfach erzählen. Ich ahne, dass meine Abende jetzt kurz werden. Dein Fabian",
            ],
            "tasks": [
                ("Wem erzählt ein altes Haus seine Geschichte?", ["dem, der langsam arbeitet", "dem, der schnell baut", "dem Besitzer", "dem Archiv"], "\"...ein altes Haus erzähle seine Geschichte nur dem, der langsam arbeite.\""),
                ("Was will der Verleger?", ["ein Buch über das Haus veröffentlichen", "das Haus kaufen", "eine Werkstatt aufmachen", "Fabian anstellen"], "\"...dass er ein Buch darüber veröffentlichen wolle.\""),
                ("Warum sagte Fabian zuerst Nein?", ["Er ist kein Schriftsteller.", "Er hat keine Zeit.", "Er mag keine Bücher.", "Das Haus ist zu alt."], "\"Ich habe zuerst Nein gesagt, weil ich kein Schriftsteller bin.\""),
                ("Was ist keineswegs nötig, sagt der Verleger?", ["ein Schriftsteller zu sein", "eine Werkstatt", "Geduld", "ein Plan"], "\"Er sagte, das sei keineswegs nötig, ich solle einfach erzählen.\""),
            ],
        },
        {
            "page": "Ein langer Brief von Fabian. Die ganze Stadt redet über die Uhr.",
            "reading": [
                "Kaum zu glauben: Nach dem Stillstand der Rathausuhr musste jemand die alte Holztreppe im Uhrturm reparieren, und die Wahl der Stadt fiel auf mich.",
                "Bei der Arbeit im Turm stieß ich auf Balken aus dem Jahr 1848, mit den Namen der Männer, die die Treppe damals gebaut hatten. Die Verbindung zu meinem schiefen Haus war mir sofort klar: Einer von ihnen hatte dort gewohnt.",
                "Seit der Aufklärung des Falls läuft die Uhr wieder, und meine Treppe führt zu ihr hinauf. Das Buch ist fast fertig. Dein Fabian",
            ],
            "tasks": [
                ("Was musste Fabian im Uhrturm reparieren?", ["die alte Holztreppe", "das Ziffernblatt", "die Glocke", "das Dach"], "\"...musste jemand die alte Holztreppe im Uhrturm reparieren, und die Wahl der Stadt fiel auf mich.\""),
                ("Worauf stieß er bei der Arbeit?", ["auf Balken mit Namen aus dem Jahr 1848", "auf einen Schatz", "auf einen alten Brief von 1790", "auf ein Vogelnest"], "\"Bei der Arbeit im Turm stieß ich auf Balken aus dem Jahr 1848, mit den Namen der Männer...\""),
                ("Was war ihm sofort klar?", ["Einer der Männer hatte im schiefen Haus gewohnt.", "Die Uhr war kaputt.", "Die Treppe war neu.", "Das Buch war fertig."], "\"Die Verbindung zu meinem schiefen Haus war mir sofort klar: Einer von ihnen hatte dort gewohnt.\""),
            ],
        },
        {
            "page": "Der letzte Brief von Fabian, mit einer Einladung in die Brunnengasse.",
            "reading": [
                "Du hast alle zwölf Abzeichen! Als ich dir den ersten Brief schrieb, war das schiefe Haus nur ein Traum, und ich hätte nie gedacht, dass wir uns so viele Briefe schreiben würden.",
                "Nächsten Sonntag ist das Haus in der Brunnengasse fertig, und die ganze Stadt darf es besuchen. Hobel hat schon einen Platz an der Tür, von dem aus er alle begrüßt.",
                "Komm bitte vorbei! Und noch etwas: Das kleine Haus nebenan steht zum Verkauf. Falls du in Sternheim bleiben willst, kenne ich einen guten Tischler. Dein Fabian",
            ],
            "tasks": [
                ("Was war das schiefe Haus beim ersten Brief?", ["nur ein Traum", "eine Werkstatt", "ein Museum", "ein Café"], "\"Als ich dir den ersten Brief schrieb, war das schiefe Haus nur ein Traum.\""),
                ("Wann ist das Haus fertig?", ["nächsten Sonntag", "morgen", "nächstes Jahr", "heute"], "\"Nächsten Sonntag ist das Haus in der Brunnengasse fertig.\""),
                ("Wo begrüßt Hobel die Gäste?", ["an der Tür", "im Garten", "auf dem Dach", "in der Werkstatt"], "\"Hobel hat schon einen Platz an der Tür, von dem aus er alle begrüßt.\""),
                ("Was steht zum Verkauf?", ["das kleine Haus nebenan", "das schiefe Haus", "Fabians Werkstatt", "der Uhrturm"], "\"Das kleine Haus nebenan steht zum Verkauf.\""),
            ],
        },
    ],
}

PEN_PALS = [RUBEN, SELIN, FABIAN]
