# Werkstatt-Log

## 2026-12-18 – Kapitel II „Schilfschuhe“ des vierten Laufs (Claude)

- Spieler: „weiter gespielt und hab auch ein bild unbenannt.png hochgeladen …“ und „ich denke wir können ein bisschen über die ersten fortschritte erzählen oder?“. 47:54 bis 64:07 min, aufgenommen von 05:41 bis 05:59 Uhr; Einschnitt: Bilanz im Plus (63:41 min) und Kleiner Vicus.
- Das Bild hat der Spieler direkt auf GitHub hochgeladen (`d2f4d7d`, `Unbenannt.png` im Hauptordner). Es trägt C2PA-Herkunftsangaben (erstellt mit ChatGPT), deren Kennungen die Datenschutzprüfung als Kontokennung meldet; persönliche Angaben stehen nicht darin. Deshalb liegt im Repo nur WebP (`saves/vierter-lauf/images/bilder/caer-octavia.webp` und `-klein.webp`), die Herkunft steht in Bildunterschrift und Q8. `Unbenannt.png` ist aus dem Hauptordner entfernt; im Verlauf von Git bleibt es.
- Bericht mit Kennzahlen und Zeitachse, sechs Tagebucheinträge, Randnotiz; Register `vierter-lauf-0011` bis `-0020`; neue Quellen Q7 bis Q9; offene Frage zu Corvinus' Auftrag; Kartenstand II (24 Inseln entdeckt). `.ac-bildtafel` neu in `roemisch.css`.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Vorschau ohne Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `6bd51ce`.

## 2026-12-17 – Kapitel I „Caer Octavia“ des vierten Laufs (Claude)

- Spieler: „so die ersten bescheidnenen anfänge sind gemacht“. 0:00 bis 47:54 min (Stichtag „Cerys Octavia 1“, von Hand gespeichert).
- Welt aus dem Kopf des Spielstands gelesen und mit der Übersicht beim Einrichten abgeglichen: `lore/welt-cerys-octavia.md`, Abschnitte „Die Welt“ und „Steckbrief“, `meta.json`, Weltkennung in `data/monitor-sources.json`. Keine weiteren Praetoren. Zwei Bezeichnungen (Waldgröße, Schutz vor Zwischenfällen) sind offen und stehen nur in `STAND.md`.
- Bericht mit Kennzahlen und Zeitachse, neun Tagebucheinträge, Randnotiz; Register `vierter-lauf-0001` bis `-0010`; neue Quellen Q4 (Welt), Q5 (Spielprotokoll und Bildschirmfotos), Q6 (Angabe des Spielers). Kartenstand I von `karte.py`, 17 von 19 Inseln entdeckt, dazu kleine Felseninseln.
- Himmelsrichtungen im Tagebuch folgen der Spielkarte: Norden liegt auf unseren Karten oben rechts.
- Im Anno-Monitor zählt der Leser jetzt auch leere Wohnhäuser; Spielstand-Version 82 (Spiel 3.0.2) ist geprüft.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Vorschau im Browser ohne Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `44af41e`.

## 2026-12-17 – Vierter Lauf „Cerys Octavia“ angelegt (Claude)

- Spieler: „Neue Figur“, das Dossier zu Cerys Octavia, zum Entwurf dann Wappen, Herrschaftsfarben und Wahlspruch mit „dann passt es“. Beides steht im Wortlaut in `lore/cerys-octavia.md`; der Adler mit der Schlange ersetzt den Schwan als Wappentier.
- Angelegt mit `new-save.mjs`: `saves/vierter-lauf/` mit Figurenkanon, Wappen, Welt (Platzhalter), Steckbrief, Register, Tagebuch, Inseln, offenen Fragen und Quellen Q1 bis Q3; Portal, README, AGENTS, ARCHITECTURE, `docs/VIERTER-LAUF.md`.
- Erscheinungsbild `data-farbe="smaragd"`, `data-stil="adler"`; neu `scripts/wappen.py` (Banner) und `wellenband()` in `ornamente.py`, beide eigene Zeichnungen. Im Inhaltsverzeichnis haben die Ziffern aller Chroniken etwas mehr Platz, weil „VIII“ an den Text stieß.
- Im Anno-Monitor kennt `karte.py` jetzt `farbe_karte` aus `meta.json`: Cerys' Inseln im Marineblau ihres Banners, mit Test.
- Geprüft: `validate-data.mjs` (4 Welten), `test-monitor-daten.py`, `test_karte.py`; Browser: Chronik, Karte und Portal ohne Konsolenfehler, ohne fremde Anfragen und ohne waagrechtes Scrollen; Bilder hell, dunkel und in 375 px angesehen.
- Es fehlen: Spieleinstellungen, Kaiser, Praetoren.
- Hochgeladen auf Freigabe („Ja, hochladen“): `d0eacdb`.

## 2026-11-15 – Kapitel II „Die Erlaubnis“ des dritten Laufs (Claude)

- Spieler: „dann das nächste kapitel ich hab soweit gespielt das der kaiser mir die möglichkeit gegeben hat in andere provinzen also latium und ägyptus zu reisen.“ 25:16 bis 56:51 min (Stichtag „Aelwen 1“, von Hand gespeichert). Im Spielstand steht Aegyptus als Provinz, Latium noch nicht; das Spielprotokoll zeigt das Anlegen von Aegyptus um 9:42 Uhr.
- Bericht mit Kennzahlen und Zeitachse, sechs Tagebucheinträge, Randnotiz; Register `dritter-lauf-0014` bis `-0027`; neue Quellen Q6 (Spielprotokoll ab 9:09 Uhr) und Q7 (Angabe des Spielers); Provinzen in der Inselliste; eine neue offene Frage (zwei große Ausgaben, Herkunft des Nomadischen Hirten). Kartenstand II von `karte.py`.
- Hochgeladen auf Freigabe („Ja, hochladen“): `b71df7d`.

## 2026-11-15 – Kapitel I „Tir Ardan“ des dritten Laufs (Claude)

- Spieler: „ich würde sagen der anfang ist gemacht und die insel steht oder?“, dann „Ja, schreiben“. 0:00 bis 25:16 min (Stichtag „Aelwen 1“), Einschnitt Kleiner Vicus (20:02 min) und Bilanz im Plus (24:02 min).
- Bericht mit Kennzahlen und Zeitachse, sechs Tagebucheinträge, Randnotiz; Register `dritter-lauf-0001` bis `-0013`; neue Quellen Q4 (Spielprotokoll) und Q5 (Angabe des Spielers). Die drei Möglichkeiten bei „Ein Wanderer kniet im Dreck“ stammen aus dem Katalog des Monitors.
- Kartenstand I von `karte.py` (Albion, 1 von 19 Inseln entdeckt), mit der Umbenennung Meriscum → Tir Ardan ab 0:08 min in `karte.json`; Aelwens Farbe auf der Karte Waldgrün.
- Hochgeladen auf Freigabe („Ja, hochladen“): `eb72e6a`.

## 2026-11-15 – Dritter Lauf: Karte gewählt (Claude)

- Spieler: „so start ist da jetzt“. Der Monitor hat vier Versuche gesehen; gewählt ist der neueste: Weltkennung `anno117-1794727599`, Seed 6917, Partie-Ordner „Aelwen“, erster Autosave um 08:26.
- Eingetragen: Seed in Welt und Kanon, Startinsel Tir Ardan (vom Spieler bei 0:08 min so benannt, im Spiel Meriscum), Startkapital 15.000 Denare, die Inseln der Praetoren (Pertinacia, Lamentium, Xihai), `world_id` in `meta.json` und `data/monitor-sources.json`. Der vorläufige Hinweis zum Neustarten im Steckbrief ist entfernt; Neustarts werden nicht erzählt.
- Die früheren Versuche bleiben im Monitor, bis der Spieler dem Aufräumen zustimmt.
- Hochgeladen auf Freigabe („Ja, hochladen“): `70c85df`.

## 2026-11-15 – Dritter Lauf angelegt: Aelwen (Claude)

- Spieler: „Ja, so bauen“. Danach kamen die Praetorenwahl (Concordia, Tarragon, Licia Ma) und „da ich auf einer start insel anfange muss ich die spielstände ein paar mal neu laden bis ich eine gute karte erwische.“
- `scripts/new-save.mjs` kennt `--stil`; angelegt mit `--id dritter-lauf --name "Aelwen" --partie "Aelwen" --untertitel "Dritter Lauf" --figur "Aelwen" --farbe waldgruen --stil keltisch`.
- Kanon `lore/aelwen.md` (Dossier wörtlich, die Persönlichkeitsbalken in Worten) und `lore/welt-aelwen.md` (Einstellungen, Kaiser und Praetoren in eigenen Worten). Chronikseite wie beim zweiten Lauf: Protagonistin, Welt, Steckbrief, Register, Tagebuch, Inseln, offene Fragen, Quellen Q1 bis Q3, Korrekturen. Dazu `docs/DRITTER-LAUF.md`, `werkstatt/dritter-lauf/STAND.md` und Waldgrün für die Karte (`karte.py` im Anno-Monitor, mit Test).
- Was nur zum ersten Kartenversuch gehört (Startinsel, Seed, Nachbarn, Weltkennung), steht nicht in der Chronik; `world_id` bleibt leer, bis der Spieler die Karte bestätigt. Ein Probelauf von `publish-monitor.py --no-push --save dritter-lauf` hatte lokal Messdaten des ersten Versuchs geschrieben und dessen Kennung eingetragen; beides wieder entfernt, nichts hochgeladen.
- README, AGENTS (Leseliste), Portal mit drittem Lauf und ARCHITECTURE nachgezogen. Datenprüfung, Skripte und Vorschau ok, die Datenschutz-Suche findet nichts.
- Hochgeladen auf Freigabe („Ja, hochladen“): `fd1b266`.

## 2026-11-15 – Dritter Lauf vorbereitet: Briefing und keltisches Erscheinungsbild (Claude)

- Spieler am 15.11.: neue Figur Aelwen (Dossier mit Steckbrief, Persönlichkeitsprofil, Geschichte vor Spielbeginn und Ausgangslage), dann Welteinstellungen, Kaiser Gnaeus Firmius Calidus und die Praetoren Concordia, Tarragon und Licia Ma. Aussehen: „Ja, keltisch“.
- `BRIEFING.md`, Abschnitt „Dritter Lauf“: Welt, Wirtschaft, Kaiser und Praetoren (Spieltexte nur in eigenen Worten), Plan für Ordner, Kanon, Aufbau, Erscheinungsbild, Werkzeuge und Bilder.
- Entwurf keltisch: `scripts/ornamente.py` erzeugt jetzt auch `assets/knotenband.svg` (Flechtband, Kachel 24 × 14) und `assets/knotenring.svg` (Ring aus zwei verflochtenen Bändern); `assets/roemisch.css` kennt `data-farbe="waldgruen"` und `data-stil="keltisch"`. In der Vorschau hell und dunkel geprüft; Schrift mindestens 4,5 : 1, Initialen mindestens 3 : 1. Ohne Triskele, solange Aelwens Zeichen offen ist.
- Gebaut auf „Ja, so bauen“, hochgeladen mit dem dritten Lauf (`fd1b266`).

## 2026-11-15 – Abschluss und Archiv beider Läufe (Claude)

- Spieler am 15.11.: „Ich würde jetzt auch meinen antonia corvina spielstand beenden. und auch den caesia varilla. können wir die ins archiv stellen?“ Auf Nachfrage: kein Schlusskapitel („Nein, so abschließen“), keine weiteren Messdaten („Nein“), Originale in den Papierkorb, Monitor beenden.
- Lokales Archiv je Partie mit Spielständen, Monitor-Sitzungen, Weltdaten, Sicherungen, Spielprotokollen und Prüfsummen, jede Datei byte-gleich geprüft. Danach die Originale in den Papierkorb; im Monitor ist keine Welt mehr gewählt, er folgt dem neuesten Spielstand.
- `data/worlds.json` und `meta.json` auf „abgeschlossen“ mit `ended`, das Portal zeigt „Erster Lauf · abgeschlossen am 15.11.2026“. Abschlussvermerk unter dem Hinweis zur Figur in beiden Chroniken (`#abschluss`); der bestehende Wortlaut bleibt. `data/monitor-sources.json` mit `abgeschlossen`, `publish-monitor.py` überspringt abgeschlossene Partien ohne `--save`, `validate-data.mjs` prüft `ended`. README (jetzt mit dem zweiten Lauf), AGENTS, docs und STAND nachgezogen.
- Caesia: erzählt bis 271:27 min, letzter Spielstand 345:06 min. Antonia: erzählt bis 554:34 min, letzter gültiger Spielstand 593:21 min, Messdaten online bis 216:50 min.
- Hochgeladen auf Freigabe („Ja, hochladen“): `b8e635b`.

## 2026-11-11 – Kapitel XI „Togen“ des zweiten Laufs (Claude)

- Spieler am 10.11.: „so dabb beenede ich mein spiel heute mit togen :)“, „Beim nächsten Mal“; am 11.11.: „dann können wir starten heut“. 517:46 bis 554:34 min, Einschnitt die ersten Togen (552:20 min).
- Bericht, sechs Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0179` bis `-0193`, Kartenstand XI mit Latium und Albion. In der Inselliste steht Veritas jetzt als Dorians Pandora‘s Beach. Die offene Frage zu Concordias Bitte um Handel ist erledigt (Vertrag bei rund 524 min), neu offen ist die Herkunft von Scorpio Africanus Minor.
- Versäumt: der Eintrag unter „In Arbeit“ vor dem Ändern; direkt unter „Zur Prüfung“ nachgetragen.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel und Kartenseite), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `803bf1a`.

## 2026-11-10 – Kapitel IX „Edelmänner“ und X „Sieben Inseln“ des zweiten Laufs (Claude)

- Spieler: „so ich denke wieder eine ganze menge passier“, dann „Ja, zwei Kapitel“; mitten in der Arbeit die Antworten zu Albion, Neapolis, Villa Victualia und Mistletown (neu Q11).
- IX: 436:25 bis 479:36 min, Einschnitt Mistletown (478:18 min), Register `zweiter-lauf-0145` bis `-0158`. X: 479:36 bis 517:46 min, Einschnitt Villa Victualia (514:59 min), Register `-0159` bis `-0178`. Je sechs Tagebucheinträge, Bericht, Randnotiz, Kartenstand mit Latium und Albion.
- Inselliste um Mistletown, Neapolis und Villa Victualia sowie fünf Inseln der Praetoren ergänzt; eine neue offene Frage (zwei verlorene Trieren, zwei Kassensprünge, Concordias Bitte um Handel).
- Das Neuladen um 14:14 Uhr hat der Monitor erkannt; der Abzweig bleibt draußen und wird nicht erzählt.
- Danach hat der Spieler bestätigt, dass „Anfas Wiegenlied“ in Manx’ Scheingefechten verloren ging und die rund 50.000 Denare bei 514 min aus den Scheingefechten kamen; beides steht jetzt in Q11, Bericht, Tagebuch und Register.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (beide Kapitel und Kartenseite), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `9d90c47`.

## 2026-11-10 – Kapitel VIII „Silber und Eisen“ des zweiten Laufs (Claude)

- Spieler: „gibts neues material?“, dann „Ja, bis zum Vertrag“. 393:50 bis 436:25 min, Einschnitt der Handelsvertrag mit Athr Iorgwyn (432:53 min), Stichtag Autosave 84.
- Nach der Mittagspause lud der Spieler den Stand von 396:23 min; kein Abzweig, der Monitor lief durch.
- Bericht, acht Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0124` bis `-0144`, eine neue offene Frage (Kassensprünge bei 405 und 428 min, Herkunft von Caemgen Sciathóir). Spieltexte zu Voada und Phoebe stehen nur sinngemäß. Kartenstand VIII mit Latium und Albion.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel und Kartenseite), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `17b5d62`.

## 2026-11-10 – Kapitel VII „Whisperwind“ des zweiten Laufs (Claude)

- Spieler: „lässt sich schon wieder was schreiben?“, dann „okey ich mach jetzt mittag“ und „ich hab auch einmal neu geladen“. 344:15 bis 393:50 min, Einschnitt die ersten Mercatoren auf Whisperwind (389:30 min), Stichtag der Spielstand vor der Mittagspause.
- Der Monitor stand von 9:59 bis 10:46 Uhr (neu gestartet auf Freigabe). `nachlese.py` holte aus dem Spielprotokoll 45 Live-Messungen nach und erkannte das Neuladen um 10:29 Uhr; 7 Messungen aus dem Abzweig sind verworfen, Autosave 75 gehört dazu und wird nicht verwendet.
- Bericht, sieben Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0112` bis `-0123`, Whisperwind in der Inselliste, die offene Frage zum verrückten Koch entfällt (Auftrag erledigt). Kartenstand VII mit Latium und Albion.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel und Kartenseite), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `ac3418a`.

## 2026-11-10 – Sonderkapitel „Der Krieg um Veritas“ des zweiten Laufs (Claude)

- Spieler: „sonderkapitel zum krieg flotten von beiden seiten die belagerung und vllt auch die feier in unser haupstadt danach?“, dazu der Rat nach dem Frieden (Albion wachsen lassen und schützen, Aegyptus noch nicht); auf den Vorschlag „Ja, so bauen“.
- Eigene Form nach Kapitel VI (`#sonderkapitel-krieg`, ohne `data-spielzeit-bis`): Bericht mit Schlachtordnung, Seeschlacht, Belagerung, Verlusten und der Lage nach dem Frieden; sechs Tagebucheinträge; Randnotiz; Register `zweiter-lauf-0105` bis `-0111`; neu Q10; Kriegskarte nach dem Spielstand bei 308:16 min.
- Gelesen aus den gesicherten Spielständen: Schiffe und Truppen beider Seiten mit Namen (`Nameable/VehicleTextGuid`), Besitzer aus `OwnerProfile`, Lage über die Inselkarte. Feier und Rat sind erzählt, die Beschlüsse sind Pläne.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel, Kriegskarte), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `4ef8b18`.

## 2026-11-10 – Kapitel VI „Begrenzter Krieg“ des zweiten Laufs (Claude)

- Spieler: „dann mach aber den krieg das nächste Kapitel, falls du fragen dazu hast kannst du sie stellen“; Antworten zu Name, Kriegsgrund, Waffenstillstand, Veritas und Frieden stehen in Q9. 250:14 bis 344:15 min, Einschnitt der von der Kaiserin erzwungene Frieden (343:37 min).
- Bericht, neun Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0086` bis `-0104`, Inselliste um Sepat des Vermissten, Radiata und das zerstörte Veritas ergänzt, Isca Corvina dort jetzt Isca Augusta, eine offene Frage. Kartenstand VI mit Latium und Albion; Umbenennung Isca Corvina → Isca Augusta in `data/karte.json`.
- Den Krieg führt der Monitor nicht (keine Diplomatie); gelesen aus `DiplomacyManager/Relations` (WarState mit Kriegspunkten, IsFeud) und dem Spielprotokoll (DeclareFeudAction, RequestCeasefireTreatyAction, MakePeaceAction, MilitaryTakeover, ChangeOwner).
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel V und VI, Kartenseite), 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `353a65a`.

## 2026-11-10 – Kapitel V „Isca Corvina“ des zweiten Laufs (Claude)

- Spieler: „dann ist heute glaub echt viel passiert“, auf den Vorschlag zweier Kapitel „Ja, Kapitel V“; der Krieg mit Alba Concordia wird Kapitel VI („dann mach aber den krieg das nächste Kapitel“). Einschnitt: Axby in Albion (245:54 min), im Spiel Isca Corvina genannt (249:29 min); Stichtag der Spielstand bei 250:14 min, der letzte des 9.11.
- Bericht, acht Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0070` bis `-0085`, neu Q9 (Antworten des Spielers vom 10.11.), Inselliste um Isca Corvina und Arenum Lucidum ergänzt. Kartenstand V mit zwei Karten, Latium und Albion; Umbenennung Axby → Isca Corvina in `data/karte.json`.
- Gefunden: Der Monitor zählt in Albion entdeckte Kartenelemente, nicht Inseln (16 gegen 9 von 19 auf der Karte). Die 15.000 Denare bei 231:03 min waren das Theater (Spieler), gesetzt bei rund 219 min, bezahlt mit der Fertigstellung. Der Krieg (284 bis 343 min) steht nicht in den Monitorzeilen, weil der Monitor Diplomatie noch nicht erfasst; gelesen aus Spielständen und Spielprotokoll.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser (Kapitel und Kartenseite, keine Konsolenfehler).
- Hochgeladen auf Freigabe („Ja, hochladen“): `353a65a`.

## 2026-11-09 – Kapitel IV „Zwei Städte“ des zweiten Laufs (Claude)

- Spieler: „und ich hab weitergespielt neues kapitel?“, dann „Ja, Kapitel IV“. Einschnitt: die ersten Equites auf Erythia (209:48 min), Stichtag die Live-Messung dort, Karte nach dem Spielstand bei 209:47 min.
- Bericht, acht Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0053` bis `-0069`, Inselliste um Caer Defod, Veritas und Flammentia ergänzt, eine neue offene Frage.
- Geprüft: `validate-data.mjs`, Browser, 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `50a44ea`.

## 2026-11-09 – Messdaten des zweiten Laufs online (Claude)

- Spieler: „Ja, Messdaten hoch“. Erster Upload für die Partie: 266 Messungen bis 216:50 min Spielzeit, aufgenommen vom 8.11. 14:44 bis 9.11. 6:39; 22 Messungen aus verworfenen Abschnitten bleiben weg.
- Vorher hat die Monitor-Sitzung die Welt berichtigt: Dorian bei 1:55 min, der Libertus bei 19:01 min, die frühen Messungen gelten wieder.
- `world_id` eingetragen, das Manifest zeigt auf `data/monitor/index.json`, Q4 verlinkt die Messdaten.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Prüfschritte der GitHub-Prüfung in einer sauberen Kopie, Suche nach Privatem.

## 2026-11-08 – Kapitel III „Mithraeum“ des zweiten Laufs (Claude)

- Spieler: „und die zweite insel ist am start“, dann „Ja, Kapitel III“. Einschnitt: Inselnahme von Mithraeum bei 150:19 min, Stichtag die erste Live-Messung danach bei 150:33 min.
- Bericht, neun Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0038` bis `-0052`, neu Q8, Kartenstand III nach dem Spielstand bei 150:26 min.
- Aus dem Spielprotokoll und dem Spielstand gelesen, was der Monitor bisher nicht führt: Concordias Geschenk (69:42 min) und Dorians Handelsvertrag und Nichtangriffspakt direkt nach der Inselnahme.
- Geprüft: `validate-data.mjs`, Browser, 375 px im Dunkelmodus ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `d44cb0e`.

## 2026-11-08 – Kapitel II „Die Villa“ des zweiten Laufs (Claude)

- Spieler: „Ja, Kapitel II“ auf den Vorschlag, bis zum Großen Vicus zu gehen. Stichtag ist der Spielstand bei 66:00 min, weil der letzte gesicherte Stand davor bei 45:19 min liegt und die Karte sonst veraltet wäre.
- Bericht, acht Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0020` bis `-0037`, neu Q7, Kartenstand II nach dem Spielstand bei 66:00 min. Die offene Frage zu Caecilias Vertrag ist durch Concordias Lieferung ersetzt.
- Geprüft: `validate-data.mjs`, Browser hell und dunkel, 375 px ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `cb58395`.

## 2026-11-08 – Kapitel I „Erythia“ des zweiten Laufs (Claude)

- Spieler: „so die erste siedlung steht“, auf die Frage nach dem Kapitel „Ja, Kapitel I“. Einschnitt: Erythia wird Kleiner Vicus (28:19 min), eine Spielminute nach dem Autosave bei 27:05 min. Bis 27:19 min führt das Spiel die Insel als Außenposten.
- Bericht, acht Tagebucheinträge, Randnotiz, Register `zweiter-lauf-0001` bis `-0019`, neu Q5 und Q6, Inseln, eine offene Frage, Startkapital im Steckbrief; Kartenstand I nach dem Spielstand bei 27:05 min.
- Gefunden: Der Monitor meldet nach dem Laden die Begegnung mit Dorian erneut und datiert sie auf das Fenster bei 19:01 min. Sie fiel bei 1:55 min; das Fenster gehört zum Libertus (Abgeleitet). Die Messdaten dieser Partie sind deshalb noch nicht veröffentlicht.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Browser hell und dunkel, 375 px ohne waagrechtes Scrollen, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `3c8d0b7`.

## 2026-11-08 – Windrose nach Spiel-Norden (Claude)

- Anlass: Das Bildschirmfoto der Spielkarte zur Wahl von Antonias Startinsel zeigt, dass das Spiel die Provinz als Raute darstellt. Norden ist deren obere Spitze, also die Richtung +x, +z. Unsere Karten stehen achsgerecht, ihr Norden liegt oben rechts; die Windrose zeigte bisher nach oben. Spieler: „Ja, drehen“.
- `karte.py` im Anno-Monitor dreht Windrose und N um 45° (`WINDROSE_DREHUNG`), dazu ein Test. Die Karte selbst bleibt achsgerecht, die Beschriftung waagrecht.
- Alle zehn Karten des ersten Laufs neu gezeichnet, die Spielstände sind dieselben. Der zweite Lauf hat noch keinen Kartenstand.
- Karten I–VI bekommen dabei, was VII und VIII seit `ff7c671` haben: Die untere Zeile der Kartusche hält Abstand zum Rahmen (gleicher Wortlaut). In `data/karte.json` steht die Farbe jetzt auch bei „Wohnhaus“, und der Schlüssel `spieler` hat seinen Platz gewechselt.
- Geprüft: Bildvergleich alt gegen neu je Karte (geändert nur die Windrose und auf I–VI die Zeile in der Kartusche), 92 Tests im Monitor, `validate-data.mjs`, `test-monitor-daten.py`, Kartenseite im Browser ohne Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `133f63f`.

## 2026-11-08 – Erythia als Ziel, Musculeum bestätigt (ChatGPT)

- Der Spieler identifiziert die von Dorian besetzte Insel als Musculeum und wählt die unbesiedelte Erythia als Ziel; Antonia nimmt Kurs dorthin. Keine Landung oder Stadtgründung bestätigt. Das bestehende Vorspiel wurde als Fortsetzung ergänzt (belegte Angaben / erzählerische Rekonstruktion getrennt), statt Kapitel I vorzeitig zu eröffnen. Commit `bac5635`. Veröffentlichung direkt vom Spieler beauftragt.

## 2026-11-08 – Vorspiel Antonia: Dorian nimmt die erkundete Insel (ChatGPT)

- Spieler schilderte seine erste Wunschinsel in Latium mit Fluss, Wasserfall und Ressourcen sowie Dorians frühere Besetzung. Das Vorspiel ist als erzählerische Rekonstruktion klar vom belegten Spielverlauf getrennt; kein Name vergeben, keine Stadt gegründet. Direktauftrag des Spielers zur Veröffentlichung. `saves/zweiter-lauf/chronik.html` (Commit `0a4ce20`).

Übergaben und Reviews, neueste oben. Nur ergänzen.

## 2026-11-08 – Zweiter Lauf: Antonia Corvina (Claude)

- Spieler: „Ich werd ein neues Anno Spiel beginnen gleich“; eigene Chronik mit neuer Figur und Tagebuch, Titel „Name · Zweiter Lauf“, Caesia läuft weiter. Freigabe „Ja, so bauen“; danach die Dossiers von Antonia Corvina und ihrem Sekretär Marcus Antonius Felix. Abgelegt in `lore/antonia-corvina.md` und `lore/marcus-antonius-felix.md`, Wortlaut des Spielers, nur als Markdown gegliedert.
- Dazu der Weltentwurf des Spielers (Kaiserin Julia Augusta, die drei Provinzen, drei Praetoren): `lore/welt-antonia-corvina.md`, ohne die Quellenvermerke und Bildreste aus dem Einfügen.
- Neu: `saves/zweiter-lauf/` (Chronik mit Figuren- und Weltkanon, Kartenseite, Daten), `docs/ZWEITER-LAUF.md`, `werkstatt/zweiter-lauf/STAND.md`, Eintrag im Portal und in `AGENTS.md`. Der erste Autosave (14:44) bestätigt Partie-Ordner „Antonia Corvina“, Kaiserin Julia Augusta, die Praetoren Dorian, Athr Iorgwyn, Concordia und Latium als Startprovinz; Weltkennung `anno117-1794145443`.
- Farben aus dem Dossier: Dunkelblau, Elfenbein, Bronze, Bordeaux als dezenter Akzent. `data-farbe="dunkelblau"` an `<html>` setzt sie in `assets/roemisch.css`, hell und dunkel.
- Werkzeuge:
  - `karte.py`: Name und Farbe je Chronik aus `meta.json`, Zeichen der Karte aus den Daten, Praetoren weichen der Farbe der Figur aus (Ersatzfarbe), lange Kartuschenzeilen bleiben im Rahmen.
  - Bereichsnummern je Provinz: Latium endet auf 64·n + 1, Albion + 2, Aegyptus + 4. Deshalb fehlten in Albion Namen und Besitz. Geprüft an allen drei Provinzen: Jede Fläche im Gitter hat ihren Bereich und umgekehrt.
  - `new-save.mjs`: neue Optionen `--untertitel`, `--figur`, `--farbe`; legt Kartenseite und `karte.json` mit an.
- Erster Lauf: Karten von Kapitel VII und VIII neu gezeichnet, Albion jetzt mit Namen und Besitz. Die Zahl „19 von 19“ auf der Karte zählt Inseln ohne Deko-Inseln, der Monitor (26) zählt sie mit.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, `test_karte.py` (15 Tests); Browser: Chronik, Kartenseite und Portal, 375 px ohne waagrechtes Scrollen, dunkel, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `ff7c671`.

## 2026-11-07 – Kapitel VII „Nach Albion“ und VIII „Bögen und Ruder“ (Claude, Nebensitzung)

- Spieler: „nächsten story denke ich agueduct und die ersten legionäre die ausgebildet werden plus tireme.“ Vorgeschlagen waren zwei Kapitel (VII bis Runlet, VIII bis zu den ersten Legionären) oder eines; Spieler: „Zwei Kapitel“.
- Quellen: der Monitor mit der Nachlese (Q3, Q10 bis 221:51 min), die Spielstände und das Spielprotokoll (Q6). Die Entscheidungszeiten in Kapitel VII stammen aus der Notiz der Nachlese.
- Kapitel VII (189:06 bis 231:01 min):
  - drittes Feuer, Öl, Beton und Equites;
  - Adlerstandarten (40.000 Denare); Tarragon siedelt mit Erlaubnis in Albion (Antica), Zara Nitu nimmt Calculus;
  - Athr Iorgwyn gegrüßt, Wein und Theater, Aegyptus;
  - Runlet bei 230:29 min.
  - Register `-0076` bis `-0088`.
- Kapitel VIII (231:01 bis 271:27 min):
  - Runlet wächst;
  - Voada von den Scáthach an Roms Herrschaft erinnert; Gnade für einen Wanderer;
  - Trireme (Werft 243:42 bis 255:28, Angriffe), Legionäre (Forschung 264:19, Ausheben, Militärgebäude ab 270:09) und Aquädukt (Zisterne ab 271:09, Infofenster), alle drei als Abgeleitet;
  - Brief „Wasser“ mit der Aqua Traiana;
  - Register `-0089` bis `-0100`.
- Karten mit `karte.py`: VII nach dem Spielstand bei 223:00 min, weil das Spiel die Stände bei 228:13 und 233:43 min überschrieben hat; VIII nach dem Spielstand bei 271:27 min. Die Spielstände sind gesichert in `Anno-Monitor/_sicherung/2026-11-07_kapitel/`. Auf den Albion-Karten fehlen Namen und Besitz (Werkzeug); dafür ist eine Sitzung vorgeschlagen.
- Geprüft:
  - `validate-data.mjs`, `test-monitor-daten.py`, HTML-Aufbau, Q-Anker;
  - Wortprüfung ohne Fund;
  - Browser: 8 Kapitel, 100 Registerzeilen, Karten VII und VIII, 375 px, dunkel, keine Konsolenfehler;
  - Einträge am Stück gelesen.
- Hochgeladen auf Freigabe („Ja, hochladen“): `5a63c5a`.

## 2026-11-07 – Messdaten nach der Nachlese (Claude, Nebensitzung)

- Die Sitzung monitor-live-zeilen-aus hat die Live-Zeilen vom 6.11., 15:18 bis 16:23, aus dem Spielprotokoll in den Monitor übernommen: 60 Live-Messungen von 165:38 bis 221:51 min und Autosave 33 (181:04 min). Die Zuordnung der drei Entscheidungen bei 220:40 min bleibt „seit 201:09“ (Variante A): Die Reihenfolge der Fenster hätte zwei Zeiten falsch gesetzt; die Belege dafür stehen für Kapitel VII in der Notiz der Nachlese.
- Messdaten neu erzeugt (`publish-monitor.py --no-push`), mit der Sitzung vom 7.11. ab 6:15: 341 Messungen bis 271:27 min, ohne Neuladen.
- Veröffentlichte Zeilen, die sich ändern:
  - berichtigt: Krankheit auf Beneventum (177:23, eingedämmt bis 182:44 min, Medici) statt „die Art steht nicht im Zeitplan“; Feuer auf Olivaria bei 207:15 min statt des Zeitraums;
  - Sammelzeilen der Spielstände entfallen zugunsten minutengenauer Live-Zeilen, darunter „Equites erstmals beobachtet (207 Bewohner)“ bei 222:13 min.
- `chronik.html`: Eintrag unter „Korrekturen“ (7. November 2026); bei Q10 der Satz, dass die Live-Zeilen jetzt auch in den Messdaten stehen.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, keine Pfade oder Dateinamen in den Messdaten, Seite im Browser (5 Korrekturen, Messdaten 294 bzw. jetzt 341, keine Konsolenfehler).
- Hochgeladen auf Freigabe („Ja, hochladen“): `441e821` (Messdaten), `ac9f841` (Korrektur).
- Spieler danach: „nächsten story denke ich agueduct und die ersten legionäre die ausgebildet werden plus tireme.“ Kapitel VII ist noch offen.

## 2026-11-06 – Kapitel VI „Öl und Krüge“ und Berichtigung von Kapitel V (Claude, Nebensitzung)

- Spieler: „lleider vergessen den monitor laufen zu lassen hoffe trotzdem was brauchbares dabei“. Gespielt hatte er von 15:18 bis 16:24, bei 165:38 bis 223:00 min, ohne Neuladen; der Monitor lief erst ab 16:23.
- Nachgelesen, nur aus Kopien:
  - Der Live-Mod schreibt ins Spielprotokoll. Mit dem Leser des Monitors (`quelle_lua._json_aus_zeile`, `aus_lua`) kamen 61 Messungen von 165:38 bis 222:13 min heraus (neue Quelle Q10).
  - Dazu die Spielstände bei 165:38, 181:04, 201:09, 220:40, 221:51 und 223:00 min (neue Quelle Q11), gelesen mit `spielstand.lies` und den Ereignisfunktionen in `messung.py`.
- Vorgeschlagen: die ersten Equites (189:06 min), daneben bis zum Speichern (223:00 min). Spieler: „Erste Equites“.
- Kapitel VI (146:09 bis 189:06 min): Bericht, sieben Tagebucheinträge mit einem Brief an die Mutter (Erinnerung an den Scherbenhügel am Tiber), Randnotiz, Register `erster-lauf-0062` bis `-0075`, eine offene Frage. Kartenstand VI mit `karte.py` aus dem Spielstand bei 181:04 min.
- Befunde:
  - Harz, Töpfer, Olivenzüchter und Pressen bringen Amphoren und Öl.
  - Ein Angriff um 152:09 min, danach ein Kriegsschiff weniger, die Werft baut Ersatz (Abgeleitet).
  - Litugenus trägt dieselbe Gegenstandskennung wie zuvor der unterschriebene Vertrag; daher vermutlich der Lohn für das Geleit.
  - Krankheit bei 177:23 min (Medici).
  - Die Villa auf Olivaria (Abgeleitet).
- Kapitel V berichtigt, mit den Werten der Monitor-Sitzung:
  - Zeitachse „133:58 bis 135:11 min“, im Bericht Auslösezeit, zweite Custodia und Lagerhaus;
  - die Ableitung zu den Unruhen aus der Randnotiz gestrichen, ebenso die offene Frage nach ihrem Beginn;
  - Eintrag unter „Korrekturen“, Register `-0061`.
  - Im Korrektureintrag der Monitor-Sitzung ist der letzte Satz auf „Kapitel V ist im nächsten Eintrag berichtigt“ geändert.
- Geprüft:
  - `validate-data.mjs`, `test-monitor-daten.py`, HTML-Aufbau, Q-Anker und Wortprüfung;
  - Browser: 6 Kapitel, 75 Registerzeilen, Karte mit Stand VI, 375 px ohne waagrechtes Scrollen, dunkel, keine Konsolenfehler;
  - Einträge am Stück gelesen.
- Hochgeladen auf Freigabe („Ja, hochladen“):
  - `637aee5`: Messdaten, 233 Messungen bis 233:43 min, mit der berichtigten Zeile der Unruhen;
  - `0eaaca4`: Kapitel VI, Berichtigung von Kapitel V und Kartenstand VI, mit den vorbereiteten Änderungen der Monitor-Sitzung.
- Offen:
  - Die Sitzung monitor-live-zeilen-aus baut die Nachlese der Live-Zeilen von 15:18 bis 16:23 in den Monitor. Danach die Messdaten neu erzeugen und mit Freigabe hochladen; dann im Quellensatz von Kapitel VI vermerken, dass die Werte ab 165:38 min auch in den Messdaten stehen.
  - Seit 16:31 hat der Spieler mit Monitor weitergespielt: Runlet in Albion bei 230:29 min (siehe `STAND.md`).

## 2026-11-06 – Ausbruchszeit der Unruhen (Claude, Monitor-Sitzung)

- Anlass: Die Chronikzeile des Monitors vom Autosave bei 135:16 min nannte als Ausbruch der Unruhen 120:12 min (Befund aus Kapitel V).
- Befund im Spielstand:
  - Die Zahl der Zwischenfälle ist bis 130:07 min 1, bei 135:16 min 3.
  - `IncidentTriggerTime` im Zeitplan ist nur ein Rechenwert. Er wird alle 3 s neu bestimmt. Rückt er in die Vergangenheit, löst der Zeitplan sofort aus, der Wert bleibt.
  - Belegt ist die Auslösezeit je Zwischenfall-Asset und Teilnehmer (`MetaIncidentManager/IncidentsTriggerTimerMap`): zweites Feuer 133:57 min, Unruhen 133:58 min.
  - Das `fx_riot` um 10:48:46 ist das Infofenster eines betroffenen Betriebs.
- Anno-Monitor: Leser, Chronik und Test umgestellt; Chronikzeile berichtigt (Feld `korrigiert`, Sicherung daneben).
- Hier lokal, nicht hochgeladen:
  - `data/monitor/tag-2026-11-06.json` neu erzeugt; nur Text und `ausbruch_ms` der Unruhen-Zeile ändern sich;
  - Eintrag unter „Korrekturen“ in `chronik.html`;
  - Befund in `STAND.md` (Kapitel V).
  - Kapitel V selbst blieb unverändert: Bericht und offene Frage nennen die alte Zeile; ob sie ergänzt werden, entscheidet der Spieler.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, HTML-Aufbau; im Anno-Monitor 44 Tests grün.
- Die Kartenzeile der Karten-Sitzung in `chronik.html` ist seit `8e3795a` online; offen ist dort nur noch die Korrektur.

## 2026-11-06 – Karte von Latium (Claude)

- Spieler: „gibs auch wieder die möglichkeit ener karte? wie brauchen es nicht so auffwendig wie in tf3 aber hübsch sollte sie trtzdem sein eher so wie iene landkkarte“. Probekarte vorgelegt, Vorschlag freigegeben: „Ja, so bauen“ (`BRIEFING.md`, Abschnitt Karte).
- Neu:
  - `saves/erster-lauf/karte.html` mit Kapitelwahl (`assets/karte.js`), Zeichen und „Wie die Karte entsteht“;
  - `data/karte.json`, Bilder in `images/karte/` (je Kapitel etwa 0,6 bis 0,7 MB in voller Größe und 0,15 MB für die Seite);
  - Doku `docs/KARTE.md`, Zeile und Kapitelschritt in `docs/ERSTER-LAUF.md`, Link „Karte“ im Kopf von `chronik.html`.
  - Das Werkzeug `karte.py` liegt im Anno-Monitor, nicht im Repo.
- Kartenstände I–V nach den Spielständen bei 16:32, 43:47, 74:59, 125:17 und 140:26 min. Für Kapitel IV der Session Backup genau am Einschnitt, gesichert aus der Nebensitzung von Kapitel V.
- Befunde:
  - Inselnamen ändern sich mit der Inselnahme: Agathea (140:26 min, ohne Besitzer) heißt ab 155:55 min Zibanitu (Zara Nitu). Die Karte von Kapitel V zeigt deshalb Agathea.
  - Olivaria steht als Umbenennung in `karte.json` (ab 126:05 min), weil der Spielstand weiter Lorica führt.
- `validate-data.mjs` prüft jetzt auch die Karte (Bilder vorhanden und höchstens 3 MB, Spielstand im Kapitel, Seite aktuell, keine Kontokennung in Bildern); die Action prüft `assets/karte.js`.
- Geprüft:
  - `validate-data.mjs` (auch mit einem fehlenden Bild als Gegenprobe) und `test-monitor-daten.py`;
  - im Anno-Monitor `test_karte.py`, 8 Tests;
  - Browser: Kapitelwahl, Link aus der Chronik, volle Größe, 375 px ohne waagrechtes Scrollen, dunkel, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `8e3795a`.

## 2026-11-06 – Kapitel V „Olivaria“ (Claude, Nebensitzung)

- Inselname: Der Spieler wollte Lorica wegen Harz und Oliven umbenennen und wählte aus fünf Vorschlägen (Olivetum, Olivaria, Olea, Pinetum, Resina) „Olivaria denke ich“. Eingetragen in `werkstatt/erster-lauf/STAND.md`, hochgeladen auf Freigabe als `89f7593` (dabei die Uhrzeit im Kopf des Stands berichtigt). Im Spiel umbenannt zu Beginn der nächsten Sitzung, live ab 126:05 min.
- Spieler: „so ich denke es ist wieder was pasiert.“ (gespielt 10:36 bis 11:18 und 11:25 bis 11:28, 125:17 bis 165:38 min, ohne Neuladen). Vorgeschlagen: die ersten Plebejer auf Olivaria (146:09 min), daneben Kleiner Vicus auf Olivaria (138:08 min) oder bis zum Speichern (163:52 min). Spieler: „Erste Plebejer“.
- Befunde:
  - Unruhen: Die Monitor-Chronik (Autosave bei 135:16 min) nennt als Ausbruch 120:12 min. Der Session Backup bei 125:17 min zählt aber nur einen Zwischenfall, und das Spielprotokoll zeigt die Unruhen-Meldung um 10:48:46, zwischen 134:07 und 135:07 min. Im Bericht als Widerspruch benannt, dazu eine offene Frage; der Monitor-Sitzung gemeldet.
  - Zweites Feuer von 133:57 bis 138:52 min (Vigiles), ein Gebäude, dessen Kennung der Katalog nicht kennt.
  - Tarragons Lieferung verschwindet zwischen 130:07 und 135:16 min aus dem Auftragsbuch; zwischen 131:06 und 132:07 min steigt die Kasse um 3.432 Denare. Steht als vermutlich bezahlt (Abgeleitet).
  - Die Hafengebäude kosten von 138:08 bis 143:08 min 100 statt 64, danach stehen zwei Kriegsschiffe in den Ausgaben, wie vor dem ersten (Abgeleitet: die Werft baute).
  - Geleitbefehl zwischen 144:08 und 145:09 min (Spielprotokoll), Vertrag „Valeria beschützen“ ab 145:36 min.
  - Zweite Inseln der Praetoren mit Namen aus dem Spielstand: Caer Morgan (Athr Iorgwyn, Albion), Zibanitu (Zara Nitu, Latium).
- `chronik.html`: Kapitel V mit Bericht (Kennzahlen, Zeitachse, Quellen Q3, Q6 und neu Q9), sieben Tagebucheinträgen und Randnotiz; Verweis im Inhalt; Inselliste mit Olivaria („bis 125:17 min Lorica“), Caer Morgan und Zibanitu; zwei offene Fragen. Register `erster-lauf-0049` bis `-0060`.
- Schreibweise nach `SCHREIBSTIL.md`, ohne Brief und ohne Erinnerung an Rom; Einträge am Stück gelesen.
- Geprüft:
  - `validate-data.mjs`, `test-monitor-daten.py` und der HTML-Aufbau;
  - Wortprüfung: zwei sachliche Verneinungen in Bericht und Randnotiz, im Tagebuch keine;
  - Browser: 5 Kapitel, 60 Registerzeilen, 375 px ohne waagrechtes Scrollen, dunkel, keine Konsolenfehler.
- Hochgeladen auf Freigabe („Ja, hochladen“): `a404828` (Messdaten, 213 Messungen bis 165:38 min) und `6272304` (Kapitel V).

## 2026-11-06 – Kapitel IV „Lorica“ (Claude, Nebensitzung)

- Spieler: „so gespielt ersten neuen schiffe seife und die erste neue insel“ (gespielt 8:14 bis 8:54, 86:30 bis 125:17 min, ohne Neuladen; der Monitor lief seit 7:59 mit Zwischenfällen und Gegenständen). Vorgeschlagen und bestätigt: Kapitel IV endet mit Lorica, der ersten neuen Insel („Ja, bis Lorica“). Während des Schreibens: „vllt auch mal den vergleich zu rom zu dem was sie jetzt durchmachen muss? und die erste seife?“, umgesetzt als Brief „Die erste Seife“.
- Befunde:
  - Lorica ist Insel 9665 in Latium. Das Spielprotokoll zeigt um 8:53:57 die Inselnahme direkt nach dem Fenster der Siedlungsrechte (`OMSettlementRights`), danach Speichern und Spielende.
  - Die Kasse fällt von 48.321 (124:36 min) auf 152 (Spielstand 125:17 min), die Grundsteuer steigt auf 300. Die rund 48.000 Denare für die Siedlungsrechte stehen als Abgeleitet.
  - Koch („Courage und Konfit-enz“): Münzen geschenkt. Der Schritt nach „Die Sohle kosten“ fehlt im Spielstand, also urteilte der Libertus allein (Abgeleitet). Pallas oleum verschwindet mit dem Auftrag.
  - „Villa des Praetors“ ist im Live-Mod die Kategorie Kulturbauten; die Verdopplung bei 121:36 min fällt mit „Tutorial: Gästehaus“ zusammen.
- `chronik.html`: Kapitel IV mit Bericht (Kennzahlen, Zeitachse, Quellen Q3, Q6), sieben Tagebucheinträgen und Randnotiz; Lorica unter „Inseln und Provinzen“; offene Frage zu den Einheiten (98 → 49 bei 104:33 min); Verweis im Inhalt. Register `erster-lauf-0037` bis `-0048`.
- Schreibweise nach `SCHREIBSTIL.md`; der Vergleich mit Rom nur im Brief, über die Mutter nichts festgelegt („unser Garten“). Einträge am Stück gelesen.
- Geprüft:
  - `validate-data.mjs` und `test-monitor-daten.py`;
  - Wortprüfung im neuen Text ohne Fund;
  - Browser per Seitentext: 4 Kapitel, 48 Registerzeilen, 375 px ohne waagrechtes Scrollen, dunkel, keine Konsolenfehler. Bildschirmfotos schlugen fehl, das Fenster lag im Hintergrund.
- Hochgeladen auf Freigabe („Ja, hochladen“): `9f866e3` (Messdaten, 160 Messungen bis 125:17 min) und `996cbe5` (Kapitel IV).

## 2026-11-06 – Kapitel III „Eisen und Segel“ (Claude, Nebensitzung)

- Spieler am Morgen: „haben sich neue geschichten ergeben?“. Er hatte von 5:42 bis 6:05 weitergespielt (64:55 bis 86:29 min, ohne Neuladen). Vorgeschlagen war als Einschnitt die Kleine Gemeinde (75:22 min, Aufnahme 6.11. 5:54); Spieler: „ja und achte dann auf unseren neuen schreibregeln SCHREIBSTIL.md“ (`docs/SCHREIBSTIL.md`, `68b2181`).
- Auf Nachfrage entschieden: Beim Piraten Caeso Regulus Syracus denkt Caesia nicht an ihren Vater (Vermutung bleibt unberührt); das Feuer hat es gegeben. Die Monitor-Sitzung fand es danach im Spielstand; selbst nachgelesen in Autosave 14 bis 16: ausgebrochen bei 71:07 min, gelöscht bis 74:53 min von den Vigiles, sechs Liberti- und zwei Plebejer-Wohnhäuser betroffen, bisher der einzige Zwischenfall. Die zweite Stadtwache (73:34 min) entstand noch während des Feuers.
- `chronik.html`: Kapitel III mit Bericht (Kennzahlen, Zeitachse, Quellen Q3, Q6, neu Q8), acht Tagebucheinträgen und Randnotiz; Verweis im Inhalt; offene Frage zum Bevölkerungssprung (74:35 bis 74:59 min um 161 bei gleich vielen Häusern).
- Schreibweise nach `SCHREIBSTIL.md`: ruhige, verbundene Sätze, keine Schlusspointen, weniger Rechnungen und Zahlen als in I und II, eine beiläufige Erinnerung an Rom. Die Einträge am Stück gelesen; einen abgehackten Einzelsatz in „Eisen“ verbunden. Kapitel I und II enthalten noch Muster, die die Regel meint; sie bleiben bis zu einer Freigabe des Spielers (Tafel unter „Offen“).
- Register `erster-lauf-0025` bis `-0036`: Leder und Sandalen, „Der verrückte Koch“ (Auftraggeber der Libertus aus Kapitel I), Segel und Hafengebäude, erste abgeschlossene Forschung, mehr Plebejer als Liberti, Tarragons Kisten, Eisen und Waffen, der Pirat, das Feuer, Essenzialistin und Pallas oleum, Kleine Gemeinde; als Abgeleitet Bevölkerung fast verdoppelt und neun Waffen ausgegeben.
- Geprüft: `validate-data.mjs`, `test-monitor-daten.py`, Wortprüfung und Kontrastmuster ohne Fund im neuen Text, Browser bei 1280 und 375 px, hell und dunkel.
- Hochgeladen auf Freigabe („Ja, hochladen“): `818b436` (Zwischenfälle im Messdaten-Skript, Monitor-Sitzung; mit Zustimmung des Spielers mitgenommen), `4d6145c` (Messdaten, 113 Messungen bis 86:29 min, neue Tagesdatei 6.11.) und `6695e44` (Kapitel III).
- Für eine Prüfung durch Codex: Die Feuerdaten stehen erst nach dem nächsten Neustart des Monitors in den Messdaten; bis dahin belegt sie Q8 (nachgelesener Autosave). Status, Wohnhäuser, Geldposten, Attribute, Lager und Praetoren liegen nur in den vollständigen Messungen.

## 2026-11-05 – Kapitel II „Brot und Ziegel“ (Claude, Nebensitzung)

- Spieler: „ich denke wir haben genug für ein kapitel 2 🙂 oder?“. Vorgeschlagen war als Einschnitt der nächste Stadtstatus, der Große Vicus (47:25 min Spielzeit, Aufnahme 17:20), als Alternative das erste Heiligtum (38:35 min). Spieler: „Beim Großen Vicus“, danach „Ja, hochladen“.
- Quellen wie in Kapitel I: Monitor-Chronik, vollständige Messungen der Läufe ab 15:09, 16:29 und 17:09, Spielprotokolle. Neu ist Q7: Autosave 4 (21:44), Autosave 8 (36:24) und „Caesia Varilla 1“ (38:35), als Kopie mit `spielstand.lies` des Monitors gelesen, schreibend nichts am Monitor. Daraus stammen die Schutzgottheit (leer bei 36:24, Ceres 7,6 bei 38:35), die Forschung (leer bei 21:44, „Attraktive Märkte“ bei 36:24), das Auftragsbuch (Vertrag „Verlorene Fracht“ von Zara Nitu bei 36:24 und 38:35) und Kisten an Bord des Flaggschiffs.
- `chronik.html`:
  - Kapitel II mit Bericht (Kennzahlen, Zeitachse, Quellen Q3, Q6, Q7), neun Tagebucheinträgen und Randnotiz;
  - Q7 unter Quellen, eine offene Frage zum Ausgang von Zara Nitus Vertrag, Verweis im Inhalt.
- Register `erster-lauf-0013` bis `-0024`: Zara Nitu gegrüßt, Villa des Praetors, Brot, Stadtwache, erste Forschung, Vertrag „Verlorene Fracht“, Ceres und erstes Heiligtum, Garum, Beneventum wieder vor Umbra, Gaius Julius Lupus, Großer Vicus; als Abgeleitet, dass Liberti zu Plebejern wurden, während die Häuser bei 68 blieben.
- `roemisch.css` ergänzt: Trennlinie zwischen Kapiteln, Bauinschrift im Tagebuch (schmal mit engerem Abstand).
- Befund beim Schreiben: Bei der Bevölkerung lag Zara Nitu nur in den Spielständen bei 36:24 und 38:35 min vor Caesia, vorher und bei 43:47 min lag Beneventum vorn. Die Bilanz der ersten Live-Messung nach dem Laden um 17:09 (+656) ist ein Ladewert und steht in keinem Text.
- Geprüft:
  - `validate-data.mjs` und `test-monitor-daten.py`;
  - Wortprüfung im neuen Text ohne Fund (der einzige Treffer steht in der Korrektur der Monitor-Sitzung);
  - Browser bei 1280 und 375 px, hell und dunkel, ohne Konsolenfehler und ohne waagrechtes Scrollen.
- Hochgeladen auf Freigabe („Ja, hochladen“): `ef48cca` (Kapitel II, Register, CSS, `STAND.md`). Die Messdaten bis 1:04 h lagen schon online (`e3214ee`).
- Für eine Prüfung durch Codex:
  - Kurzwerte, Bedürfnis- und Betriebszeilen sowie Erkundung und die Zeilen ab 43:47 min stehen in `saves/erster-lauf/data/monitor/tag-2026-11-05.json`.
  - Status, Wohnhäuser, Geldposten, Attribute und Praetoren liegen nur in den vollständigen Messungen beim Spieler, die Angaben vor 43:47 min zu Ceres, Forschung und Auftragsbuch in Q7.

## 2026-11-05 – Spezialisten und Gegenstände aus dem Monitor (Claude)

- Spieler: „haben wir auch spezialisten und items drin?“, danach „Ja, einbauen“.
- Im Anno-Monitor:
  - Katalog Schema 5 mit 760 Items (Name, Art, Seltenheit, Preis) und 126 Gebäuden und Schiffen mit Plätzen für Items.
  - Der Spielstand-Leser verfolgt die eigenen Stücke mit Ort: Lager einer eigenen Insel, eingesetzt in einem Gebäude, an Bord eines eigenen Schiffs. Treibende Fracht zählt nicht.
  - Chronikzeilen „Neuer Spezialist: …“, Ortswechsel, „Abgegeben (verkauft, verbraucht oder übergeben): …“.
  - Belohnungen von Entscheidungen tragen jetzt Item-Namen. Gesprächsschritte („Sprich mit …“) einer Entscheidung, deren Wahl feststeht, bekommen keine eigene Zeile mehr.
  - Seltenheit im Wortlaut des Spiels (Mythic heißt „heroisch“).
- Hier:
  - `scripts/monitor_daten.py` übernimmt `items` in `stand.json` (guid, ort, insel, objekt, provinz) und die Felder `item`, `item_id` der Chronikzeilen.
  - Namen stehen unter `namen.items`, `namen.item_seltenheit` und `namen.objekte`.
  - Neuer Test in `test-monitor-daten.py`, Beschreibung in `docs/MONITOR.md`.
- Hinweis aus Kapitel I erledigt: „1 71438“ ist der Spezialist Gaius Julius Lupus, Vermögensfachmann (episch).
  - Die Zeile in der Monitor-Chronik ist beim Spieler berichtigt, mit Vermerk `korrigiert`; die alte Datei liegt daneben.
  - Korrektur in `chronik.html` unter „Korrekturen“; `werkstatt/erster-lauf/STAND.md` nachgezogen.
  - Im Spielstand bei 48:21 min sitzt Gaius schon in der Villa des Praetors auf Beneventum. Die zwei Kisten aus „Verlorene Fracht“ treiben bei 50:47 min noch im Meer.
- Geprüft:
  - Anno-Monitor: 39 Tests grün, darunter Autosave 9 und 11 als feste Testkopien.
  - Hier: `test-monitor-daten.py` (7 Tests) und `validate-data.mjs`.
  - Stand aus dem echten Autosave 11 ohne private Funde.
- Noch nicht hochgeladen: wartet auf die Freigabe des Spielers, zusammen mit den neuen Messdaten.
- Nachtrag: Hochgeladen auf Freigabe („Ja, hochladen“) als `c778e0d` und `e3214ee` (Messdaten, 84 Messungen bis 1:04 h Spielzeit); „Datenqualität“ und Pages für `e3214ee` grün, live geprüft (84 Messungen, Korrektur sichtbar, Register mit 12 Zeilen, ohne Konsolenfehler). Der Monitor lief dabei noch ohne Items; sie kommen nach seinem Neustart mit dem nächsten Upload. Die Tagebuch-Sitzung (Kapitel II, „In Arbeit“) hat dazu eine Nachricht bekommen.

## 2026-11-05 – Kapitel I „Zwanzig Bretter“ (Claude, Nebensitzung)

- Auftrag über die Monitor-Sitzung: Kapitel I als Tagebuch der Protagonistin mit Bericht. Vorgeschlagen war als Einschnitt die erste Bevölkerungsstufe, die ersten Plebejer (19:33 min Spielzeit, Aufnahme 16:34), als Alternative das erste Heiligtum (38:35 min). Spieler: „Bei den Plebejern“.
- Ohne Faktenblatt geschrieben (das Skript ist offen, `scripts/` lag bei der Monitor-Sitzung), direkt aus dem Anno-Monitor: Kurzwerte und Chronik der Welt, vollständige Messungen der Läufe ab 15:09 und 16:29, die Spielprotokolle vom 5.11. und das Bildschirmfoto vom Libertus. Welche Werte nur in den vollständigen Messungen stehen, sagt die Quellenzeile des Berichts.
- `chronik.html`:
  - Kapitel I mit Kopf, Bericht (Kennzahlen, Zeitachse, Quellen Q3, Q5 und neu Q6 Spielprotokoll), neun Tagebucheinträgen und Randnotiz „Abgeleitet“;
  - „Inseln und Provinzen“ mit Beneventum, Hortia Poenitentium, Umbra und Werddon;
  - Verweis auf das Kapitel im Inhalt.
- Register `erster-lauf-0004` bis `-0012`: Inselnahmen der drei Praetoren, erste Liberti, Kleiner Vicus, Bilanz im Plus, Tarragon respektvoll gegrüßt, die ersten Plebejer; als Abgeleitet, dass Zara Nitu vor Caesia Plebejer hatte.
- `roemisch.css` ergänzt: Kapitelkopf, Zeitachse, Einträge und Formen des Tagebuchs.
- Geprüft:
  - `validate-data.mjs` und `test-monitor-daten.py`;
  - Wortprüfung (Verneinungen, KI-Wörter) ohne Fund im neuen Text;
  - Browser bei 1280 und 375 px, hell und dunkel, ohne Konsolenfehler und ohne waagrechtes Scrollen.
  - Beim Gegenlesen zwei Lagerangaben im Tagebuch an die Messungen angepasst (25 Bretter beim ersten Gang, 6 bei der Zählung mit dem Kleinen Vicus).
- Hochgeladen auf Freigabe („Ja, hochladen“): `b3e3a10` (Messdaten, 72 Messungen bis 55:22 min, Skriptstand `067fbfb` der Monitor-Sitzung) und `21d4859` (Kapitel I). „Datenqualität“ für `21d4859` grün.
- Für eine Prüfung durch Codex:
  - Spielzeiten und Kurzwerte stehen in `saves/erster-lauf/data/monitor/tag-2026-11-05.json`.
  - Status, Wohnhäuser, Lager, Betriebe am Stichtag, Geldposten und die Zahlen der Praetoren liegen nur in den vollständigen Messungen beim Spieler.
  - Die Zeiten der Inselnahmen und Ereignisfenster kommen aus dem Spielprotokoll und sind zwischen die Messungen davor und danach eingeordnet.
- Hinweis an die Monitor-Sitzung: Bei „Zwillinge in der Zwickmühle“ (47:25 bis 48:21 min) steht als Belohnung „1 71438“, der Name fehlt im Katalog.

## 2026-11-05 – Ereignisse automatisch aus dem Monitor (Claude)

- Spieler: „können wir die ereignisse nicht irgenwie erfassen anders?“, danach „Ja, einbauen“.
- Im Anno-Monitor:
  - Entscheidungen aus dem Spielstand (QuestManager), mit Titel, Wahl, Kosten und Wirkung aus den Spieldaten;
  - Erkundung (DiscoveryManager, entdeckte Inseln je Provinz);
  - aus dem Spielprotokoll Inselnahmen von Spieler und Praetoren, Ereignisfenster (genaue Spielzeit der Entscheidung) und Bildschirmfotos.
  - Am echten Lauf geprüft: Libertus (Vorrat gekauft), „Begegnung mit einem Rivalen“ (Tarragon, respektvoll gegrüßt), Latium bis 12 entdeckte Inseln, Inselnahmen von Tarragon (Hortia Poenitentium), Zara Nitu (Umbra) und Athr Iorgwyn (Werddon).
- Hier: `publish-monitor.py` lässt Ereignisfenster und Bildschirmfotos weg (`monitor_daten.oeffentlich`), neue Felder in den Ereignissen; `docs/MONITOR.md`, `docs/ERSTER-LAUF.md`. Wirksam, sobald der Spieler den Monitor neu startet.

## 2026-11-05 – Erste Insel und erste Entscheidung im Register (Claude)

- Hochgeladen auf Freigabe („Ja, hochladen“): `a6e5341` (Partie-Name, Korrektur im Steckbrief), `0321ce3` (erste Messdaten, 8 Messungen bis 5:36 min). „Datenqualität“ und Pages grün, live geprüft.
- Spieler schickte zwei Bildschirmfotos vom Ereignis „Ein Libertus grüßt dich“ mit der Frage „nehmen wir sowas auch mit auf? geht das?“. Eingetragen (lokal): Register `erster-lauf-0002` (erste eigene Insel Beneventum, Q3) und `erster-lauf-0003` (Bretter gekauft, Q5 und Q3), Q5 unter Quellen, Startprovinz im Steckbrief, Landungsort unter „Offene Fragen“, Regeln unter „Ereignisse und Entscheidungen im Spiel“ in `docs/ERSTER-LAUF.md`. Der Monitor zeigt den Kauf im Geld (17.684 bei 4:38 min, 17.009 bei 5:36 min), die Entscheidung selbst nicht; Probe dazu auf der Tafel.

## 2026-11-05 – Partie-Name korrigiert, Datenweg mit der echten Partie geprüft (Claude)

- Erster Autosave der Partie um 15:52: Im Spielstand heißt sie „Caesia Varilla“ (Partie-Ordner und Firmenname), Weltkennung `anno117-1793890256`, Seed 6949, drei Erweiterungen, Praetoren Tarragon, Athr Iorgwyn, Zara Nitu. „Cassandra“ ist das Profil der Einstellungsübersicht. `data/monitor-sources.json` und `meta.json` stehen jetzt auf `partie: "Caesia Varilla"`; mit „Cassandra“ hätte das Hochlade-Skript die Welt nie gefunden.
- Chronik: Steckbrief der Partie mit „Name im Spielstand: Caesia Varilla“ (Q3), dazu ein Eintrag unter „Korrekturen“, weil dort seit dem ersten Push „Profil im Spiel: Cassandra“ stand.
- `publish-monitor.py --save erster-lauf --no-push`: Weltkennung gefunden und eingetragen, 3 Messungen, Stand aus Live (1:38 min Spielzeit, Geld 20.000, noch ohne eigene Insel), Prüfung auf Privates bestanden. Schwierigkeit und Erweiterungen kommen jetzt auch bei einem Live-Stand aus dem Spielstand. Nicht hochgeladen.

## 2026-11-05 – Caesia Varilla als Protagonistin, Chronik „Erster Lauf“ (Claude)

- Spieler: „Bitte berücksichtige die Datei lore/caesia-varilla.md als verbindliche Charaktergrundlage für unsere AnnoChronik. Baue Caesia als Protagonistin in die Website ein. Ihre weitere Geschichte entwickeln wir anhand des tatsächlichen Spielverlaufs. das ist der erste lauf“. Das Dossier hat er selbst hochgeladen (`6977952`); das Gerüst setzt darauf auf.
- Chronik heißt jetzt „Caesia Varilla · Erster Lauf“ unter `saves/erster-lauf/` (vorher Arbeitstitel „Cassandra“, `saves/cassandra/`); „Cassandra“ bleibt als Profil im Spiel und als Partie-Ordner für den Monitor. Umbenannt: Werkstattordner, `docs/ERSTER-LAUF.md`, Registerkennung `erster-lauf-0001`.
- Neuer Abschnitt I „Die Protagonistin“ (Etikett „Figurenkanon“, Stil `.ac-kanon`, Quelle Q4): Steckbrief, Wesen, Familie, Verlobung und die Nacht der Flucht als Vorgeschichte, nah am Dossier. Offenes steht unter „Offene Fragen“; der vorgeschlagene Name des Vaters erscheint auf der Seite nicht, weil er noch nicht festgelegt ist. Kein Amt, keine Statthalterschaft.
- Leitlinien des Dossiers in `docs/ERSTER-LAUF.md` übernommen. Versalziffern in den Versalzeilen (Ziffernart wurde von der font-Kurzschreibweise zurückgesetzt). Prüfungen grün, Browser hell und dunkel, 375 px.
- Freigabe zum Hochladen: „die seite kann dann auch live geschaltet werden“, Pages hatte der Spieler eingeschaltet.

## 2026-11-05 – Gerüst angelegt (Claude)

- Auftrag des Spielers: das Repo „gleich aufsetzen wie das TF3 Git dann mit Pages“; erste Partie ist seine neue Partie vom 5.11.2026 (Profil Cassandra). Vorher Briefing mit vier Antworten (`BRIEFING.md`): Kapitel nach Meilensteinen, Tagebuch der Protagonistin, römisches Design, Messdaten im Repo.
- Angelegt: Portal `index.html`, `saves/erster-lauf/` mit Chronikseite (Titelblatt, Steckbrief der Partie, Register, Tagebuch, Inseln und Provinzen, offene Fragen, Quellen Q1 bis Q3, Korrekturen), `data/worlds.json`, `data/monitor-sources.json`, Design `assets/roemisch.css` mit Lorbeer und Mäander (`scripts/ornamente.py`), Schriften EB Garamond und Cormorant (SIL OFL, aus der TF3-Chronik).
- Datenweg: `scripts/publish-monitor.py` liest den Anno-Monitor, schreibt `saves/erster-lauf/data/monitor/` (je Aufnahmetag eine Datei, `stand.json`, `index.json`) ohne Pfade, Dateinamen und Kontokennung; `scripts/monitor_daten.py` mit Tests. Probelauf an der alten Partie „Alexandra Lupara“ (nur lokal, nichts geschrieben): 14 Messungen, 92 Chronikzeilen, umbenannte Insel richtig, keine privaten Funde.
- Prüfungen: `scripts/validate-data.mjs` (Weltregister, Manifeste, Register, Quellenanker, Messdaten, Datenschutz), Action „Datenqualität“.
- Offen: siehe `AUFGABEN.md`.
