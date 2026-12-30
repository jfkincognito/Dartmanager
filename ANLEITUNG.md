# Dartmanager – eigenständige Handy-App

Diese App läuft ohne Claude-Anmeldung und offline. Die Daten bleiben auf dem Handy, bis du sie exportierst.

## Einmalig einrichten (GitHub Pages, kostenlos)

1. Auf github.com ein Konto anlegen (falls noch keins da ist) und anmelden.
2. Oben rechts „+“ → „New repository“. Name z. B. `trainings-zaehler`, Sichtbarkeit „Public“, „Create repository“.
3. Auf der neuen Seite „uploading an existing file“ anklicken und alle Dateien aus diesem Paket hineinziehen:
   `index.html`, `sw.js`, `manifest.webmanifest`, `icon-180.png`, `icon-192.png`, `icon-512.png`. Dann „Commit changes“.
4. Im Repository „Settings“ → links „Pages“ → bei „Branch“ `main` und `/ (root)` wählen → „Save“.
5. Nach ein bis zwei Minuten steht dort die Adresse, etwa `https://DEINNAME.github.io/trainings-zaehler/`.

Hinweis: Bei „Public“ kann jeder mit der Adresse die leere App öffnen. Deine Trainingsdaten liegen aber nur auf deinem Handy, nicht bei GitHub.

## Aufs Handy holen

- iPhone: Adresse in Safari öffnen → Teilen → „Zum Home-Bildschirm“.
- Android: Adresse in Chrome öffnen → Menü ⋮ → „App installieren“ bzw. „Zum Startbildschirm hinzufügen“.
- Danach immer über das Symbol starten. Die Daten im Symbol sind getrennt von denen im Browser.
- Einmal mit Internet öffnen, danach startet die App auch offline.

## Daten ins Projekt bringen

1. In der Handy-App auf der Startseite „Alle exportieren“. Die Datei z. B. in „Dateien“ sichern oder dir selbst schicken.
2. Die Claude-Version des Dartmanagers öffnen (angemeldet) → „Importieren“ → Datei wählen → „Übernehmen“.
3. Oben rechts erscheint „im Projekt gespeichert“. Jetzt hat der Koordinator die Daten.

Mehrfach importieren schadet nicht: Neuere Stände ersetzen ältere, nichts wird doppelt angelegt.
Exportiere regelmäßig, z. B. nach jeder Einheit. Die Datei ist auch deine Sicherung, falls das Handy die Daten verliert.

## Weitermachen nach dem Schließen

Schließt du die App mitten in einer Einheit oder einem Spiel, öffnet sie beim nächsten Start dieselbe Stelle, auch eine halb ausgefüllte Reflexion. Das gilt 12 Stunden lang. Gehst du selbst zur Startseite, steht dort oben „Läuft noch“ mit der Taste „weitermachen“. Die Uhr der Einheit läuft währenddessen weiter, die Sprache musst du neu einschalten.

## Eingabe im 501

- Zahl tippen, dann „OK“ (geworfen) oder „Rest“. Die 0 liegt mittig unter der 8, ⌫ (letzte Ziffer löschen) oben neben der Anzeige.
- **Gecheckt:** Taste 1, 2 oder 3 etwa eine halbe Sekunde halten = gecheckt mit Dart 1, 2 oder 3. Das geht, sobald der Rest checkbar ist (grüner Rand), und nur bei leerer Anzeige.

## Stellen und Checken

Fester Ablauf: 2 Aufnahmen auf T20, 5 Reste, 1 Aufnahme auf T20, 5 Reste. Danach ist der Block fertig. Hat der Block ein Ziel und wird es verfehlt, lässt sich der Satz einmal wiederholen.

## Technik-Fokus (freiwillig)

Beim Start unter „Technik-Fokus“ einen Punkt wählen, z. B. Ellbogen oder Routine. Nach jeder Technikserie, nach 5 Resten und nach jedem Leg fragt die App dann mit einer Zahl von 0 (nie) bis 5 (immer), wie oft es gehalten hat. „Überspringen“ geht immer, bei „ohne“ fragt sie nicht.
Unter „+ Block“ gibt es „99er mit Fokus“: 99 Darts auf T20 in drei Serien (Stand, Ellbogen, Routine), je Aufnahme die Treffer im 20er-Segment.

## Sprache (Hände frei)

- Im Training oben „Sprache aus“ antippen, dann steht dort „Sprache an“. Das Handy fragt einmal nach dem Mikrofon.
- Jeden Satz mit dem Aktivierungswort beginnen: „Zähler, 140 geworfen“. Oder nur „Zähler“ sagen, Piep abwarten, dann den Satz.
- Die Sprechformen stehen auf der Startseite unter „Sprechformen anzeigen“.
- Funktioniert in Chrome (Android) und Safari (iPhone; dort muss Siri bzw. Diktieren eingeschaltet sein). Der Bildschirm bleibt an, solange die Sprache an ist.
- Quittung: laut, Ton und große Anzeige lassen sich in den Einstellungen einzeln abschalten.

## Autodarts (am Windows-PC)

Autodarts stellt die Würfe auf dem PC unter `http://127.0.0.1:3180/api/state` bereit. Die Handy-App kann diese Adresse aus Sicherheitsgründen nicht direkt lesen. Deshalb läuft die App für Autodarts auf dem PC selbst, über eine kleine Brücke:

1. Python 3 installieren (Microsoft Store, „Python 3.12“ oder neuer).
2. Alle Dateien (inklusive Ordner `fonts`) in einen Ordner legen, z. B. `C:\Trainings-Zaehler`.
3. Autodarts Desktop starten, Kameras laufen lassen.
4. Im Ordner doppelklicken auf `autodarts-bridge.py` (oder in der Eingabeaufforderung `python autodarts-bridge.py`).
5. Im Browser am PC `http://localhost:3181` öffnen. Im Training oben „Autodarts“ antippen: grün = verbunden.
6. Ab dann trägt Autodarts jeden Dart selbst ein (501, Checken, Bob's 27, Technikserien), mit Trefferposition.

Die Einheiten vom PC kommen wie gewohnt über „Alle exportieren“ ins Projekt.

## Synchronisierung zwischen Handy, PC und Browser

Einheiten, Vorlagen und Spiele, die fürs Training zählen, gleicht die App über dein **privates** GitHub-Repository `Dartdaten` ab. Abgleich beim Start, alle 2 Minuten während der Nutzung, nach jeder Einheit und jedem Spiel und beim Verlassen der App. Einrichtung: Startseite → „Synchronisierung“ → Konto, Repository, Zugangsschlüssel und PIN eintragen → „Verbinden und abgleichen“. Auf jedem Gerät einmal.

## Datenschutz

- Die App lädt nichts von fremden Servern (Schriften liegen in der App) und verbindet sich nur mit `api.github.com` und der Brücke auf dem eigenen PC.
- Abgleich nur mit privaten Repositories; bei einem öffentlichen Repository verweigert die App den Abgleich.
- Der Zugangsschlüssel gilt nur für `Dartdaten` und nur für „Contents“. Er liegt nur auf dem Gerät, mit PIN verschlüsselt. Bei Verlust des Geräts: Schlüssel bei GitHub widerrufen (Settings → Developer settings → Fine-grained tokens → Revoke).
- Mitspieler werden vor dem Hochladen durch „Gegner 1, 2 …“ ersetzt; Spielerprofile bleiben auf dem Gerät (abschaltbar).
- Die Brücke ist nur auf dem eigenen PC erreichbar und gibt nur die App-Dateien heraus.

## Updates

Wenn es eine neue Version gibt, ersetzt du `index.html` (und falls geändert `sw.js`) im Repository. Die App holt sich die neue Version beim nächsten Start mit Internet.
