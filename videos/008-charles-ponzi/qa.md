# Endkontrolle

| Prüfung | Wert | OK |
|---|---|---|
| Länge über 8:00 | 8:50 | ✅ |
| Auflösung 1920x1080 | 1920x1080 | ✅ |
| Lautheit -15 bis -13 LUFS | -14.6 | ✅ |
| Datei unter 299 MB (Upload) | 209 MB | ✅ |
| Thumbnail 1280x720, unter 2 MB | 1280x720, 0.42 MB | ✅ |


## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar (Name im Bild/Ton) | 0–5 s: Kästchen „Boston · Juli 1920 · der Fall Charles Ponzi“, Name gesprochen bei ≈ 6 s |
| Erste offene Frage | ≈ 9 s („Aber hat er es überhaupt?“) |
| Versprechen | ja (Zeile 7: wie der Trick funktionierte, wer ihn durchschaute, warum sein Name für Betrug steht) |
| Hook-Länge bis „… heutigen Nachtausgabe“ | ≈ 70 s (Kapitel 1 bei 1:10) |

## Sprache
- ASR (Parakeet) aller 70 Zeilen. Neu eingesprochen nach Umformulierung: Z. 3 („Und er zahlt“ → „Und dann zahlt er“), Z. 12 („spült“ → „wäscht“), Z. 15 („Scheck“ → „Unterschrift“), Z. 51 („Schecks“ → „Zahlungen von Ponzis Konto“), Z. 68 („War Ponzi“ → „Wer also war Charles Ponzi wirklich?“).
- Stichproben im fertigen Ton (1:35, 5:00, 7:50, je 20 s): Stimme über Musik verständlich, Text erkannt.

## Faktencheck (unabhängiger Agent, vor dem Einsprechen)
- 1 MUSS: Z. 60 Prozesse in Massachusetts (1922 Freispruch, 1924 uneinige Jury, Feb. 1925 schuldig – Commonwealth v. Ponzi 1926) → korrigiert.
- Präzisierungen eingearbeitet: Z. 12 (Jobs), Z. 39 (Mehrheit gekauft), Z. 44 (Zahlen laut Barron), Z. 48 (Auszahlungen laut Gericht).
- Quellen-Links per WebFetch geprüft (alle in beschreibung.txt erreichbar).

## Ton (doku-ohren)
- earshot critique (Profil fern/Simplicissimus/Netflix): **launch-grade, 0 critical, 0 major**, 20/23 im Bereich (minor: Sub, Präsenz, Luft etwas niedrig). −14,6 LUFS, −2,3 dBTP, loudest 3 s +3,1 LU.
- sk.py check: −14,6 LUFS, TP −2,3 dBTP, 106 Schnitte, 76 % mit Onset ±100 ms. sheet.png angesehen.
- Gemini (gemini-3.8-flash, 3-flash-preview 429), Vorschau 0–2 Min.: **8/10**, Stimme klar über Musik, kein Clipping. Hinweise: Schreib-/Papiergeräusch bei 1:56 zu laut, Geldzähler bei 0:20 zu trocken → beide Gains gesenkt, Ton neu gemischt. „Nebelhorn“ bei 1:21 gibt es nicht (Halluzination).
- Keine neuen Sounds: nur abgenommene Sounds aus assets/sfx; Schlagzeile = newspaper-slap-01 (Laurin 29.11.2026).

## Rechts-Check
- Keine echten Fotos, keine Logos/Flaggen (Prompts „no logos, no flags“), keine Gewalt.
- Alle Personen des Falls verstorben; Madoff (verstorben 2021) nur mit belegtem Auffliegen 2008, von hinten gezeichnet.
- KI-Hinweis in der Beschreibung; YouTube: „Veränderte oder synthetische Inhalte: Ja“.

## Kosten
- 52 Panels à 0,75 (quality low) ≈ 39 + 2 Heros ≈ 2,5 + 76 Sprachzeilen (inkl. 6 Neueinsprachen) ≈ 90 → **≈ 132 Credits** (Kontostand 382,9 → 251,3).
