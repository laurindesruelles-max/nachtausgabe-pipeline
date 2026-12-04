# Geräusche (assets/sfx)

> **Regel (Laurin 22.11.2026):** Sounds zuerst bei **Freesound** suchen (`sk.py find … --channel <kanal>` macht das automatisch, wenn `FREESOUND_KEY` gesetzt ist), danach Bestand. **Laurins abgesegnete Goldsmith-Sounds dürfen alle Kanäle nutzen.** Nur der **Kapitel-Sound ist je Kanal exklusiv**: Goldsmith braam + boom · Meisterwerk industrial_electromagnetic_launcher_01 · Unterbau ub_hit · Denkmuster klang · Nachtausgabe cinematic_boom_01. Jeder neue Sound vorher durch earshot + Gemini-Casting (Skill doku-ohren); Piep-/Daten-Töne sind erlaubt, wenn sie gut klingen.

**Update (Laurin 19.11.2026): Gemeinsame Sound-Bibliothek für alle Kanäle** – zusätzlich zu diesem Ordner dürfen alle Effekte aus `laurindesruelles-max/sound-bibliothek` genutzt werden, gefiltert nach dem Stilprofil des Kanals (README dort, `sk.py find … --channel <kanal>`). Musik bleibt kanal-eigen. Die Regel vom 17.11. („nur eigene Effekte“) gilt damit nicht mehr.

Gesäubert: Hochpass 60 Hz, Anfangsstille entfernt, −20 LUFS. Nur passend zum Bild einsetzen.

| Name | Zweck | Quelle | Lizenz |
|---|---|---|---|
| air-hiss-01 | Dampf (Lok, Bahnsteig) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| ambience-rain-03 | Regen (nur in Regen-Panels) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| car-door-opening-and-closing-01 | Autotür | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| cardboard-box-close-01 | Kiste/Karton | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| cinematic-boom-01 | Kapitelkarte/Titeltafel (leise) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| coin-dropped-on-wooden-table-01 | Münze/Geld | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| daily-20260923-hushed-crowd-walla-short | leise Menschenmenge, Gericht | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| door-close-01 | Tür zu | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| door-knock-01 | Klopfen | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| door-lock-01 | Schloss | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| empty-banknote-counter-01 | Geldzähler (Zähler-Grafik) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| factory-machinery-ambience-01 | Druckmaschine | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| footsteps-concrete-03 | Schritte Straße | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| footsteps-stone-01 | Schritte Flur | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| glass-clink-01 | Gläser | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| hammer-01 | Richterhammer | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| impact-crate-break-08 | Fass/Kiste zerschlagen | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| impact-slam-35 | Schlagzeile knallt (Erkennungssound, zusammen mit logo-reveal-01; kein Stempel – der gehört Goldsmith) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| iron-gate-01 | Gefängnistor | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| keys-jingling-01 | Schlüssel (Gefängnis) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| lighter-flick-01 | Feuerzeug | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| logo-reveal-01 | Titeltafel | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| match-strike-01 | Streichholz/Zigarre | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| office-camera-08 | Kamera-Blitz (Fotografen) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| paper-fabric-card-flip-06 | Umblättern (Seitenwechsel, Akten) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| paper-fabric-crumple-36 | Papier/Zeitung/Umschlag | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| reveal-impact-01 | Enthüllung (Name) | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| scroll-unroll-01 | Buch/Papier aufschlagen | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| short-video-whoosh-01 | leiser Schwenk zwischen Panels | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| water-pour-10 | Flüssigkeit ausgießen | Hugging Face flreey/sfxmint-cc0-sound-effects (sample/) | CC0 |
| clock_tick | Zeitsprung-Uhr | sound-bibliothek (goldsmith: metronome-ticking-01) | CC0 |
| glass_shatter_01 | Panel zerbricht | sound-bibliothek (SFXMint, Hugging Face flreey/sfxmint-cc0-sound-effects) | CC0 |
| machine_engine | Extrablatt (Druckmaschine, leise) | sound-bibliothek (goldsmith: mechanical-engine-39) | CC0 |
| newspaper-slap-01 | Schlagzeile knallt – **Standard, von Laurin freigegeben 29.11.2026** (Gemini-Casting 27.11.2026: PREMIUM, ersetzt impact-slam-35 = CHEAP) | Freesound 67034 „Newspaper_1.wav“, waterboy920 | CC0 |
| book-drop-08 | trockener Treffer (Gemini-Casting 27.11.2026: PREMIUM) | Freesound 484904 „Book Drop - 8“, SpaceJoe | CC0 |
| phone-ring-01 | Telefon/Münztelefon klingelt (mechanische Doppelglocke) – Gemini-Casting 04.12.2026: **PREMIUM** (old_phone_01 = CHEAP, 1970_telephone_ring_4 = OK) | sound-bibliothek phone_ring (goldsmith: office-ringtone-01) | CC0 |
