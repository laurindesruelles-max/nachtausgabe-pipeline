# Endkontrolle

| Prüfung | Wert | OK |
|---|---|---|
| Länge über 8:00 | 8:51 | ✅ |
| Auflösung 1920x1080 | 1920x1080 | ✅ |
| Lautheit -15 bis -13 LUFS | -14.6 | ✅ |
| Datei unter 299 MB (Upload) | 210 MB | ✅ |
| Thumbnail 1280x720, unter 2 MB | 1280x720, 0.39 MB | ✅ |

Weitere Pflichtpunkte (von Hand eintragen): Spracherkennung aller Zeilen, unabhängiger Faktencheck, Rechts-Check.

## Hook-Prüfung
| Punkt | Wert |
|---|---|
| Thema klar (Antwerpen, Tresor offen) | Sekunde 0–5 ✅ |
| Offene Frage (gesprochen) | Sekunde ≈ 35 ❌ (Ziel ≤ 15 – Szene 1–4 baut erst das Rätsel auf; nächstes Mal Frage in Zeile 2) |
| Versprechen | ja (Zeile 7) ✅ |
| Hook-Länge | 66 s bis „… heutigen Nachtausgabe“ ✅ (≤ 75) |

## Stimme / Spracherkennung
- Alle 66 Zeilen mit engine/asr.py geprüft. Neu eingesprochen: Z. 17 („Gut zwei Jahre“ → „Güd“), Z. 34 („Ein Fach“ → „Einfach“), Z. 54 („Seine drei Komplizen bekommen je“ → „Szene 3 … ihr“).
- Stichproben im fertigen Ton (0:40, 4:10, 8:00, je 20 s): Stimme über Musik einwandfrei erkannt.
- „Notarbartolo“ erkennt ASR als „Notar Bartolo“ (Aussprache korrekt), „Coup“ als „Kuh“ (korrekte Aussprache).

## Ton (doku-ohren)
- earshot critique gegen doku_profil.json: **launch-grade, 20/23, 0 critical, 0 major** (minor: wenig Sub, wenig Luft/Präsenz).
- Endmix nachträglich: True Peak −0,2 → −2,4 dBTP (Limiter + −0,6 dB), −14,6 LUFS, LRA 4,1 LU, Musik unter Stimme 16,3 dB.
- sk.py check: Exit 0, Bildbogen angesehen (keine Lücken, Musik durchgehend).
- Gemini (gemini-3-flash-preview, 0–2 Min.): 6/10, Stimme „hervorragend verständlich“; behauptetes „Kau-Geräusch“ bei 0:45 im 20-s-Gegencheck **nicht bestätigt** (Gemini listete dort erfundene Vogel-/Tastaturgeräusche → Halluzination). Vorschläge: Stimme etwas Raum, mehr Room-Tone.
- Keine neuen Sounds (nur abgenommenes Kit; Schlagzeile = newspaper-slap-01, freigegeben 29.11.).

## Faktencheck (separater Agent, 11.12.2026)
- 3 MUSS eingearbeitet vor dem Einsprechen: Z. 12 unbelegtes Justiz-Zitat ersetzt; Z. 36 „123 von 160 laut Ermittlern“ → frühe Berichte 123, spätere 109; Z. 55 „nie gefunden“ → „fast alle fehlen bis heute“.
- 10 Präzisierungen eingearbeitet (Z. 4, 13, 21, 23, 38, 39, 41, 42/51 Zitat-Reihenfolge, 58, 61).
- Quellen-Links per WebFetch geprüft (Wikipedia, AP/Seattle Times, IDEX 2005 + 2009, Guinness, Brussels Times; weitere durch Recherche-Agent). wired.com war nicht abrufbar → nicht in der Beschreibung.

## Rechts-Check
- Keine Logos, keine echten Fotos (alle Panels gezeichnet), keine Gewalt.
- Notarbartolo lebt: Verurteilung 2005 und Haft belegt; alle seine Angaben als „laut Notarbartolo / so erzählt er“ gekennzeichnet; angeblicher Auftraggeber nicht genannt; Diamanten im Auto 2009 ohne Verbindung zur Beute, Anwaltsposition genannt.
- Komplizen nur mit Spitznamen, rechtskräftig verurteilt (IDEX 22.05.2005). König der Schlüssel: keine Andeutungen.
- KI-Hinweis in der Beschreibung ✅.

## Kosten
- 54 Bilder à 0,75 (quality low) + 2 Heros à 1,25 + 69 Sprachzeilen ≈ 80 Credits (774,1 → 693,7).
