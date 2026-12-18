# Cerys Octavia · Vierter Lauf

Vierte Partie der AnnoChronik, angelegt am 17.12.2026. Erzählt wird sie im Tagebuch der Protagonistin Cerys Octavia, Statthalterin von Albion. Die Entscheidungen des Briefings stehen in `BRIEFING.md`, Abschnitt „Vierter Lauf“. Wie weit erzählt ist: `werkstatt/vierter-lauf/STAND.md` und `werkstatt/AUFGABEN.md`.

Für Kapitel, Ereignisse und Entscheidungen, Tagebuch, Regeln aus dem Auftrag des Spielers und den Datenweg gilt `docs/ERSTER-LAUF.md` sinngemäß, dazu `docs/SCHREIBSTIL.md`. Hier steht, was im vierten Lauf anders ist. Die Partien bleiben getrennt: Figuren, Orte und Ereignisse der früheren Läufe kommen hier nicht vor. Praetoren mit Namen, die es dort auch gab, sind in dieser Partie neue Figuren.

## Wo was liegt

| Datei | Inhalt |
|---|---|
| `saves/vierter-lauf/chronik.html` | Die Chronik: Titelblatt mit Banner und Wahlspruch, die Protagonistin, Wappen, die Welt, Steckbrief der Partie, Register, Tagebuch (Kapitel), Inseln und Provinzen, offene Fragen, Quellen, Korrekturen. Handgeschrieben. |
| `lore/cerys-octavia.md` | Charakterdossier und Wappen des Spielers, verbindlicher Kanon. Ändert nur der Spieler oder eine Sitzung auf seinen Wunsch. |
| `lore/welt-cerys-octavia.md` | Einstellungen, Kaiser und Nachbarn der Partie, gelesen aus dem Spielstand. Was der Spieler dazu festlegt, geht vor. |
| `saves/vierter-lauf/data/` | `meta.json`, `manifest.json`, `events.json` (Register, append-only), `karte.json`, später `monitor/` (Messdaten, von `scripts/publish-monitor.py`). |
| `saves/vierter-lauf/karte.html`, `images/karte/` | Karte, je Kapitel ein Stand, von `karte.py` im Anno-Monitor (siehe `docs/KARTE.md`). |

## Cerys und ihr Kanon

1. **Das Amt steht fest.** Cerys ist von Beginn an Statthalterin von Albion. Das Jahr 117 nennt den Anfang, danach zählt die Spielzeit; weitere Jahreszahlen gibt es nicht.
2. **Beinamen:** „Die Goldene“ und „Herrin der Meere“ strebt sie an. Andere nennen sie erst so, wenn das Spiel einen Anlass liefert.
3. **Pläne sind Pläne.** Eigenes Imperium, Monumente und Dynastie beschreibt das Tagebuch als Vorhaben. Nach außen ist Rom Partner; dass sie Rom als langfristigen Rivalen sieht, steht nur in ihrem Tagebuch.
4. **Widersprüche zeigen.** Ihre Haltung zu Sklaverei und Strafe gehört zur Figur und wird als Widerspruch zu ihrem Freiheitsbegriff erzählt, ohne Verklärung. Taten dieser Art kommen nur vor, wenn der Spieler sie vorgibt. Unschuldige Kinder zu töten kommt für sie nie infrage.
5. **Beziehungen:** Die junge Frau, die sie zurückließ, bleibt ohne Namen und ihr Schicksal offen, bis der Spieler etwas festlegt. Neue Beziehungen und die Tochter gibt ebenfalls er vor.
6. **Charakterprofil:** Die Werte sind erzählerisch, keine Spielwerte.
7. **Wappentier** ist der Adler mit der Schlange. Der goldene Schwan aus der ersten Fassung des Dossiers ist vom Spieler ersetzt und kommt nicht vor.
8. **Wahlspruch:** Numquam iterum serviam. – Niemals wieder werde ich dienen. Sparsam verwenden, etwa in einer Inschrift oder am Ende eines Briefs, den niemand in Rom liest.

**Offen** bleiben die Namen ihrer Eltern und Großeltern, des Händlers, des vorgesehenen Ehemanns und der jungen Frau, die Herkunft des Namens Octavia, der genaue Weg ins Amt und ihre Hauptstadt.

## Stimme

Cerys liest Menschen und schreibt auf, was sie verraten. Sie hat Sinn für Stoffe, Speisen, Licht und Farben, und sie rechnet in Gewinn und Abhängigkeit: wer wem etwas schuldet, was eine Gefälligkeit kostet. So bleibt sie unterscheidbar von Antonia, die an Wirkung und Ordnung denkt, und von Aelwen, die knapp ihre eigene Rechnung führt.

## Die Welt

Startprovinz ist Albion, ohne Startinsel; die erste Insel heißt Caer Octavia. Kaiser ist Gnaeus Firmius Calidus, weitere Praetoren gibt es keine (`lore/welt-cerys-octavia.md`). Was das Spiel über Kaiser, Händler und Piraten schreibt, erscheint nur in eigenen Worten.

## Erscheinungsbild

`data-farbe="smaragd"` und `data-stil="adler"` an `<html>`, auf der Grundlage von `assets/roemisch.css`:

- Smaragdgrün und Gold sind Cerys' persönliche Farben: Smaragd für Kopf, Fuß, Links und Figurenkanon, Gold für Linien, Ornamente und Initialen, helles Perlmutt als Papier, dunkel ein „Nachtmeer“. Kühler als das Waldgrün des dritten Laufs.
- Ihr Banner ist marineblau mit silbernem Adler, gezeichnet von `scripts/wappen.py` (`assets/adlerbanner.svg`). Es steht auf dem Titelblatt an der Stelle des Lorbeers, mehrfarbig als Bild statt als Maske.
- Das Wellenband („laufender Hund“) ersetzt den Mäander (`scripts/ornamente.py`, `assets/wellenband.svg`).
- Auf der Karte tragen ihre Inseln und Wohnhäuser das Marineblau des Banners: `farbe_karte` in `meta.json` geht dort vor `farbe`. Ein Praetor in ähnlicher Farbe (Tarragon) bekommt auf ihren Karten eine andere.

## Bilder

Spielgrafik (Porträts, Wappen aus der Praetorenwahl) und Bildschirmfotos mit dem Kontonamen kommen nicht auf die Seite. Bilder, die der Spieler beisteuert, kommen nach `saves/vierter-lauf/images/bilder/` als WebP (groß und `-klein`), mit Bildunterschrift und Quelle; steht in der Datei, womit sie erstellt sind (etwa ChatGPT in den C2PA-Angaben), steht das dabei.

## Anno-Monitor

Weltkennung `anno117-1797538169`, Partie-Ordner „Cerys Octavia“. Frühere Versuche werden nicht erzählt. Hochladen nur mit Freigabe des Spielers: `py -3 scripts/publish-monitor.py --save vierter-lauf`.
