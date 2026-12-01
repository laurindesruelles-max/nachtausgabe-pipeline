# Endkontrolle 004 – D. B. Cooper (01.12.2026)

| Prüfung | Wert | OK |
|---|---|---|
| Länge über 8:00 | 9:39 | ✅ (Ziel 8:15–9:30 knapp überschritten) |
| Auflösung 1920x1080 | 1920x1080 | ✅ |
| Lautheit | −15,4 LUFS (qa.py), True Peak −1,9 dBTP (sk.py, nach AAC) | ✅ |
| Musik unter Stimme | 16,9 dB (Regel ≥ 16 dB) | ✅ |
| Datei (Upload-Kopie) | 234 MB | ✅ |
| Thumbnails A/B | 1280x720, 0,30 MB | ✅ |
| 2D-Motion-Clips | 12 (Zeilen 8, 21, 23, 28, 34, 37, 44, 47, 50, 55, 59, 68), Frame für Frame auf Glitches geprüft: 0 | ✅ |
| Bild-Drehbuch | `engine/bilddrehbuch.py` → OK, 18,9 Ereignisse/Min (2 Warnungen: Frage „Geld“ nach 19 s aufgelöst, „Fundort“ bleibt offen – gewollt) | ✅ |
| Standbilder | 11 Stills + 18 Frames des fertigen Videos angesehen, keine abgeschnittene Schrift | ✅ |
| earshot critique (doku_profil) | **launch-grade, 0 major**, 20/23 (3 minor: wenig Sub-Bass, Präsenz und „Luft“) | ✅ |
| sk.py check | Exit 0, 70 % der Schnitte mit Onset ±100 ms, Bildbogen `qa_sound/sheet.png` angesehen | ✅ |
| Spracherkennung (alle 70 Zeilen) | 9 Zeilen umformuliert + neu eingesprochen (8, 15, 20, 24, 28, 41, 43, 49, 51) | ✅ |
| Spracherkennung fertiger Ton (Stichproben 1:00, 4:10, 8:40) | Stimme über Musik verständlich | ✅ |
| Gemini hört Vorschau (gemini-3-flash-preview, Einstieg + Sprung-Szene) | 8,5/10; Hinweise: mehr Foley-Details, Musik-Bass unter Stimme etwas absenken, Whooshes variieren (für nächstes Video notiert) | ✅ |
| Neue Sounds | keine – nur abgenommenes Kit (assets/sfx), Schlagzeile = newspaper-slap-01 (Laurin 29.11.) | ✅ |
| Unabhängiger Faktencheck (Agent, vor dem Einsprechen) | 0 MUSS, 6 Präzisierungen eingearbeitet (Vorhang statt Tür, Rast/Lagerfeuer statt Picknick, „mehr als ein Dutzend“ Nachahmer, Kontrollen = Folge der ganzen Entführungswelle, Cooper-Klappe nach Nachahmern vorgeschrieben) | ✅ |
| Quellen-Links | 9 Links von den Recherche-/Faktencheck-Agenten aufgerufen (HTTP 200) | ✅ |
| Rechts-Check | keine Logos (Flugzeuge ohne Airline-Bemalung), keine echten Fotos, keine Gewalt (Bombe nur als Koffer mit Drähten), Täter unbekannt, McCoy (verstorben) nur mit FBI-Ausschluss, keine weiteren Verdächtigen genannt, Brian Ingram nur mit belegtem Fund, KI-Hinweis in Beschreibung | ✅ |

## Hook-Prüfung
- Thema klar: Sekunde 0–5 (Mann an der offenen Hecktreppe + Erzählkästchen „Flug 305 · 24. November 1971“), Name „D. B. Cooper“ bei ≈ 0:15 ✅
- Offene Frage: „Wer war der Mann aus der letzten Reihe? Und hat er diesen Sprung überhaupt überlebt?“ ≈ 0:30 ⚠️ (Ziel ≤ 15 s; davor 3-stufige Eskalation)
- Versprechen: ja („wie die Entführung ablief, welche Spuren er hinterließ und warum der Fall bis heute offen ist“)
- Hook-Länge bis „… heutigen Nachtausgabe“: ≈ 50 s ✅ (Ziel ≤ 75 s)

## Master
`MASTER_LINEAR=1 MASTER_I=15 MASTER_LIM=0.58 DUCK=0.68 SWELL=1.6 TITLE_GAIN=6 TITLE_BOOM=0.6` (wie 003).

## Technik-Fund
Remotion `concurrency: 2` erzeugte in allen 12 Clips 10–35 % Kachel-Glitch-Frames → `render.mjs` jetzt `concurrency: 1`, Clips neu gerendert, 0 Glitches.
