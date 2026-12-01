"""Episode 004 – D. B. Cooper. Panel-Effekte, Overlays, Geräusche, Kapitel, 2D-Motion-Clips.
Zeiten in Overlays/SFX sind Sekunden relativ zum Sprechbeginn des Panels.
MOTION (Pflicht, mind. 8): Zeilen ohne KI-Panel, der Clip zeigt die Grafik in einem Panel auf der Comicseite.
Schlagzeilen-Sound newspaper-slap-01 (von Laurin freigegeben 29.11.2026)."""
from engine import *

TITLE_AFTER = 7
TITLE_LINES = ["D. B. COOPER", "DER SPRUNG INS NICHTS"]
TWIST = 6
N_PANELS = 70
FIRST_CHAPTER_LABEL = "Der Mann, der verschwand"
EXTRA_LINE = "EXTRABLATT  ·  PORTLAND  ·  1971"
CH_PAUSE = 3.0
FLIP_GAP = 1.25
HEADLINE_SFX = "newspaper-slap-01"
DUCK = 0.62          # Musik unter Sprache >= 16 dB unter der Stimme (Laurin 24.11.2026)

MOTION = {
 8: ("map", dict(label="24. NOVEMBER 1971", view=[-122.45, 46.55, 8000], pins=[dict(lonlat=[-122.60, 45.59], label="PORTLAND"), dict(lonlat=[-122.31, 47.45], label="SEATTLE")],
                 threads="chain", counter=dict(value=30, suffix=" MIN.", label="FLUG 305, CA."))),
 21: ("counter", dict(label="DIE FORDERUNG", value=200000, suffix=" $", items="money", caption="NUR IN 20-DOLLAR-SCHEINEN")),
 23: ("stack", dict(label="DIE FORDERUNGEN", cards=[["200.000 $", "in 20-Dollar-Scheinen"], ["4 FALLSCHIRME", "2 Haupt-, 2 Reserveschirme"], ["TANKWAGEN", "bereit in Seattle"]], symbol="?", question="Warum vier?")),
 28: ("counter", dict(label="DAS LÖSEGELD", value=10000, suffix=" SCHEINE", items="money", caption="CA. 8,6 KG · NUMMERN AUF MIKROFILM")),
 34: ("flow", dict(label="SEINE ANWEISUNGEN", nodes=[dict(icon="clock", label="Langsam fliegen"), dict(icon="eye", label="Unter 3.000 m"),
                                                    dict(icon="gear", label="Fahrwerk unten"), dict(icon="gear", label="Klappen 15°"), dict(icon="lock", label="Ohne Druck")])),
 37: ("map", dict(label="DAS ZIEL", view=[-111.0, 34.0, 1000], pins=[dict(lonlat=[-122.31, 47.45], label="SEATTLE"), dict(lonlat=[-119.77, 39.50], label="RENO · TANKEN"),
                                                                    dict(lonlat=[-99.13, 19.43], label="MEXIKO-STADT")], threads="chain")),
 44: ("map", dict(label="DER SPRUNG · VERMUTET", view=[-122.6, 46.0, 30000], pins=[dict(lonlat=[-122.68, 45.52], label="PORTLAND"), dict(lonlat=[-122.67, 45.86], label="SPRUNG? · 20:13")],
                  threads="none")),
 47: ("flow", dict(label="DIE NACHT · 24.11.1971", nodes=[dict(icon="clock", label="19:40 Start"), dict(icon="lock", label="20:00 Treppe offen"),
                                                         dict(icon="gear", label="20:13 Heck hebt sich"), dict(icon="eye", label="23:02 Reno")])),
 50: ("flip", dict(teaser="Auf dem Ticket steht ...", front=dict(icon="doc", title="DAN COOPER"), back=dict(title="D. B. COOPER", sub="Ein Fehler der Presse"), at=2.2)),
 55: ("counter", dict(label="10. FEBRUAR 1980", value=5800, suffix=" $", items="money", caption="3 BÜNDEL · COLUMBIA-FLUSS")),
 59: ("grid", dict(label="BIS 1976", n=60, icon="person", value=800, suffix="+", caption="VERDÄCHTIGE GEPRÜFT", hot=1)),
 68: ("stack", dict(label="DREI DEUTUNGEN", cards=[["TOT", "beim Sprung in den Wäldern"], ["ÜBERLEBT", "und das Geld versteckt"], ["UNBEKANNT", "nie verdächtigt"]], symbol="?", question="Was glaubst du?")),
}
_M = dict(fx=[], ov=[], sfx=[], drift=(0, 0))
HLC = dict(center=(W / 2, 880))

P = {
 1: dict(fx=[RAIN(0.35), L((0.2, 0.56), 0.05, 0.35, 1), BR(0.03, 1.2)], ov=[C("Flug 305 · 24. November 1971 · über Washington", size=56, big=True)], sfx=[], drift=(-0.3, 0)),
 2: dict(fx=[RAIN(0.45), PU((0.47, 0.55), 0.1, 0.3, 1.6)], ov=[C("200.000 Dollar · ein Fallschirm")], sfx=[], drift=(0.3, 0)),
 3: dict(fx=[PU((0.82, 0.12), 0.05, 0.4, 2.0), BR(0.03)], ov=[HL("SPURLOS", 2.0, scale=0.9, **HLC)], sfx=[], drift=(0, 0.3)),
 4: dict(fx=[SM((0.5, 0.3), 0.8, 0.3), L((0.35, 0.18), 0.08, 0.35, 2)], ov=[], sfx=[("factory-machinery-ambience-01", 0.0, 0.2)], drift=(0.3, 0)),
 5: dict(fx=[L((0.55, 0.45), 0.08, 0.35, 3), TL([(0.2, 0.3), (0.45, 0.7), (0.55, 0.65)], 0.3, 3.0)], ov=[C("45 Jahre Ermittlungen")], sfx=[], drift=(-0.3, 0)),
 6: dict(fx=[SM((0.82, 0.35), 0.8, 0.3), L((0.8, 0.3), 0.08, 0.35, 4)], ov=[], sfx=[], drift=(0, -0.3)),
 7: dict(fx=[FL([(1.0, (0.6, 0.3)), (2.5, (0.3, 0.25))]), BR(0.03)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 1 – Der Passagier
 8: _M,
 9: dict(fx=[RAIN(0.25), L((0.5, 0.15), 0.08, 0.3, 5)], ov=[C("Flughafen Portland · Ticketschalter")], sfx=[("coin-dropped-on-wooden-table-01", 2.2, 0.3)], drift=(0.3, 0)),
 10: dict(fx=[PU((0.5, 0.5), 0.12, 0.3, 1.6)], ov=[C("„Dan Cooper“")], sfx=[("paper-fabric-crumple-36", 0.3, 0.25)], drift=(0, -0.3)),
 11: dict(fx=[L((0.5, 0.1), 0.08, 0.3, 6)], ov=[WA("DAN COOPER", "GESUCHT", "1971", (0.40, 0.10, 0.62, 0.55), 0.8, center=(1450, 560))], sfx=[], drift=(-0.3, 0)),
 12: dict(fx=[PU((0.5, 0.6), 0.1, 0.3, 1.4)], ov=[], sfx=[("footsteps-stone-01", 0.2, 0.3)], drift=(0.3, 0)),
 13: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 7), BR(0.03)], ov=[C("Letzte Reihe · Platz 18 E")], sfx=[], drift=(0, -0.3)),
 14: dict(fx=[SM((0.25, 0.7), 0.8, 0.3)], ov=[C("Portland · 14:50 Uhr")], sfx=[("air-hiss-01", 0.3, 0.3)], drift=(0.3, 0)),
 15: dict(fx=[SM((0.45, 0.35), 0.7, 0.35), L((0.5, 0.15), 0.06, 0.3, 8)], ov=[], sfx=[("lighter-flick-01", 1.6, 0.35), ("glass-clink-01", 0.4, 0.2)], drift=(-0.3, 0)),
 16: dict(fx=[PU((0.55, 0.5), 0.08, 0.3, 1.5)], ov=[], sfx=[("paper-fabric-card-flip-06", 1.2, 0.25)], drift=(0, -0.3)),
 17: dict(fx=[L((0.4, 0.15), 0.08, 0.3, 9)], ov=[], sfx=[], drift=(0.3, 0)),
 18: dict(fx=[BR(0.03)], ov=[("bubble", 0.6, None, dict(lines=["Lesen Sie den Zettel lieber.", "Ich habe eine Bombe."], pos=(900, 60)))], sfx=[], drift=(-0.3, 0)),
 19: dict(fx=[TL([(0.2, 0.3), (0.5, 0.45), (0.5, 0.5)], 0.0, 2.6)], ov=[HL("BOMBE AN BORD", 3.6, scale=0.8, **HLC)], sfx=[("paper-fabric-crumple-36", 0.2, 0.25)], drift=(0, 0)),
 20: dict(fx=[PU((0.5, 0.55), 0.12, 0.4, 1.0), L((0.5, 0.1), 0.06, 0.3, 10)], ov=[], sfx=[("door-lock-01", 0.4, 0.3)], drift=(0.3, 0)),
 21: _M,
 22: dict(fx=[RAIN(0.3), L((0.7, 0.4), 0.08, 0.35, 11)], ov=[C("Seattle-Tacoma · Flughafen")], sfx=[("car-door-opening-and-closing-01", 1.0, 0.3)], drift=(-0.3, 0)),
 23: _M,
 24: dict(fx=[L((0.5, 0.6), 0.1, 0.35, 12), BR(0.03)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 2 – Die Übergabe
 25: dict(fx=[L((0.5, 0.65), 0.1, 0.35, 13)], ov=[C("Captain William Scott")], sfx=[], drift=(-0.3, 0)),
 26: dict(fx=[SM((0.5, 0.3), 1.0, 0.25), BR(0.03)], ov=[C("rund 2 Stunden Warteschleife")], sfx=[], drift=(0.3, 0)),
 27: dict(fx=[L((0.3, 0.1), 0.06, 0.3, 14)], ov=[C("„ein kleines technisches Problem“")], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.25)], drift=(0, -0.3)),
 28: _M,
 29: dict(fx=[FL([(0.5, (0.45, 0.35)), (1.5, (0.45, 0.35)), (2.5, (0.45, 0.35))]), L((0.55, 0.12), 0.08, 0.3, 15)], ov=[], sfx=[("office-camera-08", 0.5, 0.3), ("office-camera-08", 1.5, 0.3)], drift=(0.3, 0)),
 30: dict(fx=[L((0.8, 0.55), 0.06, 0.35, 16), PU((0.3, 0.75), 0.06, 0.3, 1.8)], ov=[C("Seattle · 17:46 Uhr")], sfx=[("air-hiss-01", 0.5, 0.25)], drift=(-0.3, 0)),
 31: dict(fx=[L((0.5, 0.2), 0.08, 0.35, 17)], ov=[C("Tina Mucklow, Flugbegleiterin")], sfx=[("footsteps-concrete-03", 0.4, 0.3)], drift=(0.3, 0)),
 32: dict(fx=[L((0.6, 0.4), 0.06, 0.3, 18), BR(0.03)], ov=[C("36 Passagiere frei")], sfx=[("footsteps-concrete-03", 0.2, 0.3)], drift=(0, -0.3)),
 33: dict(fx=[SM((0.5, 0.4), 0.6, 0.3)], ov=[("bubble", 0.8, None, dict(lines=["Er war nicht nervös.", "Eher nett."], pos=(1000, 60)))], sfx=[], drift=(-0.3, 0)),
 34: _M,
 35: dict(fx=[SM((0.5, 0.75), 1.0, 0.3), BR(0.03)], ov=[C("Klappen 15 Grad · Fahrwerk draußen")], sfx=[], drift=(0.3, 0)),
 36: dict(fx=[PU((0.6, 0.6), 0.12, 0.35, 1.3), TL([(0.2, 0.3), (0.55, 0.55), (0.6, 0.6)], 0.4, 2.6)], ov=[], sfx=[], drift=(0, -0.3)),
 37: _M,
 38: dict(fx=[RAIN(0.4), L((0.5, 0.6), 0.1, 0.4, 19)], ov=[C("Seattle · 19:40 Uhr")], sfx=[("air-hiss-01", 0.4, 0.3)], drift=(0.3, 0)),
 # Kapitel 3 – Der Sprung
 39: dict(fx=[L((0.5, 0.2), 0.08, 0.35, 20)], ov=[], sfx=[("footsteps-stone-01", 0.3, 0.25)], drift=(-0.3, 0)),
 40: dict(fx=[TL([(0.8, 0.3), (0.5, 0.5), (0.45, 0.55)], 0.0, 2.8)], ov=[], sfx=[], drift=(0, -0.3)),
 41: dict(fx=[PU((0.5, 0.4), 0.08, 0.5, 2.5)], ov=[C("ca. 20:00 Uhr · Treppe offen")], sfx=[], drift=(0.3, 0)),
 42: dict(fx=[L((0.4, 0.3), 0.08, 0.3, 21)], ov=[("bubble", 2.0, None, dict(lines=["Nein!"], pos=(1300, 80)))], sfx=[], drift=(-0.3, 0)),
 43: dict(fx=[SH(-0.25), RAIN(0.35)], ov=[C("20:13 Uhr")], sfx=[], drift=(0.3, 0)),
 44: _M,
 45: dict(fx=[RAIN(0.4), BR(0.04)], ov=[C("Kein Mond · dichte Wolken")], sfx=[], drift=(0, 0.3)),
 46: dict(fx=[RAIN(0.35), BR(0.03)], ov=[], sfx=[], drift=(-0.3, 0)),
 47: _M,
 48: dict(fx=[TL([(0.1, 0.4), (0.5, 0.5), (0.8, 0.5)], 0.0, 2.6)], ov=[C("Reno · 23:02 Uhr"), HL("DIE KABINE IST LEER", 2.2, scale=0.75, **HLC)], sfx=[("footsteps-stone-01", 0.0, 0.3)], drift=(0.3, 0)),
 49: dict(fx=[FL([(0.6, (0.4, 0.4)), (2.2, (0.6, 0.5))]), TL([(0.2, 0.4), (0.4, 0.5), (0.45, 0.5)], 0.0, 2.0)], ov=[], sfx=[("office-camera-08", 0.6, 0.3), ("office-camera-08", 2.2, 0.3)], drift=(0, -0.3)),
 50: _M,
 51: dict(fx=[RAIN(0.3), SM((0.5, 0.6), 1.0, 0.25)], ov=[C("Frühjahr 1972 · Suche in den Wäldern")], sfx=[("footsteps-concrete-03", 0.4, 0.25)], drift=(0.3, 0)),
 # Kapitel 4 – Die Spur im Sand
 52: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 22)], ov=[CL(0.0, 2.8, dir=1, y0=1971, y1=1976, center=(1450, 470))], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.25)], drift=(-0.3, 0)),
 53: dict(fx=[BR(0.03)], ov=[CL(0.0, 2.8, dir=1, y0=1976, y1=1980, center=(1450, 470))], sfx=[("paper-fabric-card-flip-06", 0.6, 0.25)], drift=(0.3, 0)),
 54: dict(fx=[SM((0.7, 0.4), 0.8, 0.25), PU((0.45, 0.7), 0.1, 0.3, 1.6)], ov=[C("Tena Bar · Columbia-Fluss · 10. Februar 1980")], sfx=[], drift=(0, -0.3)),
 55: _M,
 56: dict(fx=[L((0.5, 0.15), 0.1, 0.35, 23), PU((0.4, 0.55), 0.1, 0.3, 1.4)], ov=[HL("ES IST DAS LÖSEGELD", 3.0, scale=0.75, **HLC)], sfx=[("paper-fabric-card-flip-06", 0.4, 0.25)], drift=(0.3, 0)),
 57: dict(fx=[PU((0.7, 0.3), 0.1, 0.35, 1.4), BR(0.03)], ov=[C("Fundort ≠ vermutete Absprungzone")], sfx=[], drift=(-0.3, 0)),
 58: dict(fx=[TL([(0.1, 0.3), (0.5, 0.6), (0.48, 0.62)], 0.0, 3.0)], ov=[C("über 190.000 Dollar fehlen")], sfx=[], drift=(0, -0.3)),
 59: _M,
 60: dict(fx=[L((0.5, 0.15), 0.1, 0.35, 24)], ov=[C("Richard McCoy · April 1972")], sfx=[("footsteps-concrete-03", 0.4, 0.25)], drift=(0.3, 0)),
 61: dict(fx=[PU((0.3, 0.3), 0.08, 0.3, 1.6), BR(0.03)], ov=[C("Utah · festgenommen 2 Tage später")], sfx=[("car-door-opening-and-closing-01", 3.0, 0.3)], drift=(-0.3, 0)),
 62: dict(fx=[SM((0.6, 0.3), 0.7, 0.3), L((0.5, 0.15), 0.08, 0.3, 25)], ov=[HL("AUSGESCHLOSSEN", 3.2, scale=0.85, **HLC)], sfx=[], drift=(0, -0.3)),
 63: dict(fx=[L((0.6, 0.15), 0.08, 0.3, 26), PU((0.5, 0.5), 0.1, 0.25, 1.6)], ov=[C("1972 · mehr als ein Dutzend Nachahmer")], sfx=[("paper-fabric-crumple-36", 0.5, 0.25)], drift=(0.3, 0)),
 64: dict(fx=[PU((0.35, 0.45), 0.1, 0.3, 1.5)], ov=[], sfx=[("cardboard-box-close-01", 2.0, 0.25)], drift=(-0.3, 0)),
 65: dict(fx=[TL([(0.2, 0.3), (0.55, 0.5), (0.5, 0.55)], 0.0, 2.6)], ov=[C("die „Cooper Vane“")], sfx=[], drift=(0, -0.3)),
 66: dict(fx=[PU((0.5, 0.5), 0.1, 0.3, 1.4)], ov=[CL(0.0, 2.4, dir=1, y0=1980, y1=2001, center=(1450, 470))], sfx=[], drift=(0.3, 0)),
 67: dict(fx=[L((0.5, 0.15), 0.1, 0.35, 27), BR(0.03)], ov=[C("Juli 2016"), HL("FALL EINGESTELLT", 2.4, scale=0.85, **HLC)], sfx=[("door-close-01", 0.6, 0.3)], drift=(-0.3, 0)),
 68: _M,
 69: dict(fx=[RAIN(0.35), L((0.5, 0.4), 0.06, 0.35, 28)], ov=[("bubble", 0.4, None, dict(lines=["Hat er überlebt?", "Schreib es in die Kommentare!"], pos=(900, 60)))], sfx=[], drift=(-0.3, 0)),
 70: dict(fx=[RAIN(0.25), L((0.5, 0.25), 0.08, 0.4, 29), BR(0.03, 4.0)], ov=[C("Abonnieren · Glocke aktivieren", a=1.0, size=64)], sfx=[("paper-fabric-crumple-36", 0.5, 0.25)], drift=(0.3, 0)),
}
CHAPTERS = {8: ("KAPITEL 1", "DER PASSAGIER", 2), 25: ("KAPITEL 2", "DIE ÜBERGABE", 3), 39: ("KAPITEL 3", "DER SPRUNG", 4), 52: ("KAPITEL 4", "DIE SPUR IM SAND", 5)}
PRE = {3: 0.6, 19: 0.6, 23: 0.4, 43: 0.6, 48: 0.6, 55: 0.5, 56: 0.4, 62: 0.5, 67: 0.5, 68: 0.6}
