# Endkontrolle 005 – Die Pizza Connection (04.12.2026)

| Prüfung | Wert | OK |
|---|---|---|
| Länge über 8:00 | 10:15 | ✅ Pflicht erfüllt · ⚠️ Ziel 8:15–9:30 um 45 s überschritten (70 Zeilen, 1.060 Wörter, Sprechzeit 8:19) |
| Auflösung 1920x1080 | 1920x1080 | ✅ |
| Lautheit | −15,2 LUFS (qa.py), True Peak −1,2 dBTP (sk.py, nach AAC) | ✅ |
| Musik unter Stimme | 17,6 dB (Regel ≥ 16 dB) | ✅ |
| Datei (Upload-Kopie) | 236 MB | ✅ |
| Thumbnails A/B | 1280x720, 0,30 MB | ✅ |
| 2D-Motion-Clips | 14 (Zeilen 9, 11, 21, 24, 29, 31, 37, 39, 41, 45, 48, 62, 64, 69), Frame für Frame auf Kachel-Glitches geprüft: 0 | ✅ |
| Datengrafiken | Karte ×3, Zähler ×4, Balken, Ablauf ×2, Raster, Code, Fahndungs-Flip, Akten-Stapel | ✅ |
| Bild-Drehbuch | `engine/bilddrehbuch.py` → OK, 18,5 Ereignisse/Min (1 Warnung: Frage „Italien“ nach 14 s aufgelöst) | ✅ |
| Standbilder | 15 Stills angesehen, keine abgeschnittene Schrift | ✅ |
| Lücken ohne neuen Reiz > 22 s (ton_bericht) | 0 | ✅ |
| earshot critique (doku_profil) | **launch-grade, 0 major**, 20/23 (3 minor: wenig Sub-Bass, Präsenz, „Luft“). Vorher 1 major (Ende −3,6 LU) → Schluss-Treffer, jetzt +1,5 LU | ✅ |
| sk.py check | Lautheit ok, 82 % der Schnitte mit Onset ±100 ms, Bildbogen `qa_sound/sheet.png` angesehen | ✅ |
| Spracherkennung (alle 70 Zeilen) | 5 Zeilen umformuliert + neu eingesprochen (7 „wehrt“, 33 „Ibiza Connection“, 38 „zillionischen“, 63 „Juliane“, 69 „Kotwörter“) | ✅ |
| Spracherkennung fertiger Ton (Stichproben 1:00, 4:40, 8:40) | Stimme über Musik verständlich | ✅ |
| Gemini hört Vorschau (gemini-3-flash-preview, 0:00–2:00) | 6/10. Hinweise: Uhr-Ticken zu laut (1:33), Zersplittern billig (1:50), Stimme trocken, Effekte „Library“. Umgesetzt: CLOCK_GAIN/SHATTER_GAIN 0,6 | ⚠️ |
| Neuer Sound | `phone-ring-01` (Bestand sound-bibliothek, Goldsmith-CC0) – Gemini-Casting: PREMIUM (Freesound old_phone_01 = CHEAP, 1970_telephone_ring_4 = OK) | ✅ |
| Unabhängiger Faktencheck (Agent, vor dem Einsprechen) | 1 MUSS (Zeugen-/Beweiszahlen unbelegt → „rund 300 Zeugen“ nach FBI Grapevine) + 9 Präzisierungen eingearbeitet | ✅ |
| Quellen-Links | 10 Links aufgerufen (Faktencheck-Agent + WebFetch FBI, TIME, vLex, Irish Examiner) | ✅ |
| Rechts-Check | keine Logos, keine echten Fotos, keine Gewalt (Galante-Mord nur angedeutet, Mazzara/Alfano aus der Distanz), Catalano (lebt) nur mit Urteil 1987 und „laut FBI“, Vito Badalamenti als freigesprochen, KI-Hinweis in Beschreibung | ✅ |

## Hook-Prüfung
- Thema klar: Sekunde 0–5 (Pizzeria in Oregon, Illinois + Erzählkästchen), Pizzeria = Thumbnail-Motiv ✅
- Offene Frage: „Warum interessiert sich das FBI ausgerechnet für diese Pizzeria?“ ≈ 0:07 ✅
- Versprechen: ja („wie der Ring funktionierte, wie das FBI ihn knackte und wie der Boss in Madrid in die Falle ging“)
- Hook bis „… heutigen Nachtausgabe“: ≈ 72 s ✅ (Ziel ≤ 75 s), Kapitel 1 ab 1:22

## Master
`MASTER_LINEAR=1 MASTER_I=15 MASTER_LIM=0.58 DUCK=0.68 SWELL=1.6 TITLE_GAIN=6 TITLE_BOOM=0.6 CLOCK_GAIN=0.6 SHATTER_GAIN=0.6 END_FADE=0.3`
Schluss: `cinematic-boom-01` als letzter Treffer (earshot: Ende lag 3,6 LU unter dem Körper).
