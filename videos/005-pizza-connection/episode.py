"""Episode 005 – Die Pizza Connection. Panel-Effekte, Overlays, Geräusche, Kapitel, 2D-Motion-Clips.
Zeiten in Overlays/SFX sind Sekunden relativ zum Sprechbeginn des Panels.
MOTION (Pflicht, mind. 8): Zeilen ohne KI-Panel, der Clip zeigt die Grafik in einem Panel auf der Comicseite.
Schlagzeilen-Sound newspaper-slap-01 (von Laurin freigegeben 29.11.2026)."""
from engine import *

TITLE_AFTER = 8
TITLE_LINES = ["DIE PIZZA CONNECTION", "HEROIN AUS DER PIZZERIA"]
TWIST = 5
N_PANELS = 70
FIRST_CHAPTER_LABEL = "Die Pizzeria in Illinois"
EXTRA_LINE = "EXTRABLATT  ·  NEW YORK  ·  1984"
CH_PAUSE = 3.0
FLIP_GAP = 1.25
HEADLINE_SFX = "newspaper-slap-01"
DUCK = 0.62          # Musik unter Sprache >= 16 dB unter der Stimme (Laurin 24.11.2026)

MOTION = {
 9: ("map", dict(label="SIZILIEN", view=[13.6, 37.75, 9000], pins=[dict(lonlat=[13.17, 38.17], label="CINISI"), dict(lonlat=[13.36, 38.12], label="PALERMO")], threads="none")),
 11: ("grid", dict(label="DIE KOMMISSION", n=12, icon="person", caption="DAS OBERSTE GREMIUM DER MAFIA", hot=1)),
 21: ("flow", dict(label="DIE FABRIK", nodes=[dict(icon="doc", label="Türkei: Morphinbase"), dict(icon="gear", label="Sizilien: Labor"),
                                               dict(icon="clock", label="Atlantik"), dict(icon="eye", label="USA: Pizzerien")])),
 24: ("counter", dict(label="1975 – 1984 · SCHÄTZUNG FBI", value=1.6, dec=1, suffix=" MRD. $", items="money", caption="HEROIN FÜR DEN US-MARKT")),
 29: ("counter", dict(label="JULI – DEZEMBER 1980", value=1, suffix=" TONNE", items="money", caption="BARGELD VERLÄSST DIE USA")),
 31: ("flow", dict(label="DER KREISLAUF", nodes=[dict(icon="doc", label="Bargeld"), dict(icon="lock", label="Schweiz"),
                                                 dict(icon="doc", label="17,5 Mio. $"), dict(icon="gear", label="ca. 1.770 kg Morphinbase")])),
 37: ("counter", dict(label="DIE LAUSCHER", value=93, suffix="", items="none", caption="ABHÖRAKTIONEN · JEDE RICHTERLICH GENEHMIGT")),
 39: ("cipher", dict(label="DER CODE", text="KÄSE · TOMATEN · HEMDEN", caption="Was heißt das wirklich?")),
 41: ("map", dict(label="DIE SPUR", view="world", pins=[dict(lonlat=[-43.2, -22.9], label="RIO · MÜNZTELEFONE"), dict(lonlat=[-74.0, 40.7], label="NEW YORK"),
                                                       dict(lonlat=[13.36, 38.12], label="PALERMO")], threads="chain")),
 45: ("map", dict(label="7. APRIL 1984", view=[-1.5, 40.0, 3200], pins=[dict(lonlat=[-3.70, 40.42], label="MADRID")], threads="none")),
 48: ("flip", dict(teaser="Er nennt sich Paulo Alves Balboa ...", front=dict(icon="doc", title="P. A. BALBOA"), back=dict(title="BADALAMENTI", sub="8. April 1984 · Madrid"), at=2.0)),
 62: ("bars", dict(label="22. JUNI 1987", title="DAS STRAFMASS", unit=" J.", bars=[["Badalamenti", 45, True], ["Catalano", 45, True]])),
 64: ("counter", dict(label="PALERMO · MAXI-PROZESS", value=474, suffix="", items="none", caption="ANGEKLAGTE")),
 69: ("stack", dict(label="DIE TARNUNG", cards=[["DIE PIZZERIA", "Bargeld, Lieferungen, Telefon"], ["DIE GEHEIMSPRACHE", "Käse, Tomaten, Hemden"]], symbol="?", question="Was war raffinierter?")),
}
_M = dict(fx=[], ov=[], sfx=[], drift=(0, 0))
HLC = dict(center=(W / 2, 880))

P = {
 1: dict(fx=[L((0.82, 0.48), 0.08, 0.35, 1), BR(0.03, 1.2)], ov=[C("Oregon, Illinois · 3.800 Einwohner", size=56, big=True)], sfx=[], drift=(-0.3, 0)),
 2: dict(fx=[L((0.85, 0.35), 0.08, 0.3, 2), PU((0.4, 0.4), 0.1, 0.3, 1.6)], ov=[], sfx=[("car-door-opening-and-closing-01", 0.3, 0.2)], drift=(0.3, 0)),
 3: dict(fx=[TL([(0.8, 0.6), (0.3, 0.4), (0.22, 0.38)], 0.4, 2.6)], ov=[], sfx=[], drift=(0, -0.3)),
 4: dict(fx=[L((0.55, 0.15), 0.08, 0.35, 3), PU((0.88, 0.75), 0.1, 0.3, 1.4)], ov=[HL("KÄSE  =  HEROIN", 4.2, scale=0.85, **HLC)], sfx=[("phone-ring-01", 0.0, 0.22)], drift=(0.3, 0)),
 5: dict(fx=[L((0.15, 0.4), 0.08, 0.35, 4), BR(0.03)], ov=[C("New York · Illinois · Wisconsin")], sfx=[], drift=(-0.3, 0)),
 6: dict(fx=[FL([(1.2, (0.6, 0.3)), (3.0, (0.3, 0.3))]), BR(0.03)], ov=[], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.25), ("office-camera-08", 1.2, 0.3)], drift=(0.3, 0)),
 7: dict(fx=[PU((0.3, 0.25), 0.1, 0.3, 1.5), L((0.7, 0.3), 0.08, 0.3, 5)], ov=[], sfx=[], drift=(0, -0.3)),
 8: dict(fx=[L((0.55, 0.25), 0.08, 0.35, 6), BR(0.03)], ov=[C("Madrid · April 1984")], sfx=[("footsteps-stone-01", 0.4, 0.25)], drift=(0.3, 0)),
 # Kapitel 1 – Der Onkel aus Cinisi
 9: _M,
 10: dict(fx=[L((0.25, 0.25), 0.08, 0.3, 7)], ov=[CL(0.0, 2.6, dir=-1, y0=1984, y1=1963, center=(1450, 470)), WA("GAETANO BADALAMENTI", "DER ONKEL", "1963", (0.18, 0.22, 0.45, 0.78), 2.8, center=(1450, 560))], sfx=[], drift=(-0.3, 0)),
 11: _M,
 12: dict(fx=[SH(-0.25), L((0.3, 0.2), 0.08, 0.35, 8)], ov=[HL("VERSTOSSEN", 2.6, scale=0.85, **HLC)], sfx=[("door-close-01", 1.8, 0.3)], drift=(0.3, 0)),
 13: dict(fx=[SM((0.5, 0.35), 0.8, 0.2), BR(0.03)], ov=[C("Sizilien → Amerika")], sfx=[], drift=(0, -0.3)),
 14: dict(fx=[SM((0.12, 0.85), 0.8, 0.35), L((0.75, 0.2), 0.08, 0.3, 9)], ov=[C("Brooklyn · die „Zips“")], sfx=[], drift=(-0.3, 0)),
 15: dict(fx=[L((0.2, 0.15), 0.08, 0.3, 10)], ov=[C("Queens · eine Bäckerei"), WA("SALVATORE CATALANO", "DER BÄCKER", "1987 VERURTEILT", (0.3, 0.2, 0.62, 0.8), 2.4, center=(1450, 560))], sfx=[], drift=(0.3, 0)),
 16: dict(fx=[PU((0.3, 0.25), 0.1, 0.3, 1.6)], ov=[C("Oregon, Illinois"), WA("PIETRO ALFANO", "DER NEFFE", "1984", (0.22, 0.25, 0.45, 0.98), 1.8, center=(1450, 560))], sfx=[], drift=(0, -0.3)),
 17: dict(fx=[L((0.6, 0.35), 0.06, 0.3, 11), SM((0.62, 0.5), 0.6, 0.3)], ov=[CL(0.0, 2.4, dir=1, y0=1963, y1=1979, center=(1450, 470)), C("Brooklyn · Juli 1979")], sfx=[("glass-clink-01", 2.8, 0.2)], drift=(0.3, 0)),
 18: dict(fx=[SM((0.62, 0.45), 0.8, 0.3), BR(0.03)], ov=[], sfx=[("footsteps-concrete-03", 0.2, 0.3)], drift=(-0.3, 0)),
 19: dict(fx=[L((0.45, 0.1), 0.08, 0.35, 12)], ov=[], sfx=[("paper-fabric-crumple-36", 0.4, 0.25)], drift=(0, -0.3)),
 20: dict(fx=[SM((0.72, 0.15), 0.8, 0.3), PU((0.35, 0.35), 0.1, 0.3, 1.5)], ov=[C("Türkei · Sizilien · USA")], sfx=[("factory-machinery-ambience-01", 0.0, 0.18)], drift=(0.3, 0)),
 21: _M,
 22: dict(fx=[RAIN(0.3), L((0.45, 0.45), 0.06, 0.35, 13)], ov=[C("über den Atlantik")], sfx=[], drift=(-0.3, 0)),
 23: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 14), PU((0.4, 0.7), 0.1, 0.3, 1.5)], ov=[], sfx=[("coin-dropped-on-wooden-table-01", 1.2, 0.3)], drift=(0.3, 0)),
 24: _M,
 25: dict(fx=[TL([(0.1, 0.2), (0.5, 0.6), (0.55, 0.55)], 0.2, 3.0)], ov=[], sfx=[], drift=(0, -0.3)),
 # Kapitel 2 – Das Geld im Koffer
 26: dict(fx=[L((0.5, 0.12), 0.08, 0.35, 15)], ov=[C("Kleine Scheine · Hartschalenkoffer")], sfx=[("empty-banknote-counter-01", 0.5, 0.25), ("door-lock-01", 3.2, 0.3)], drift=(-0.3, 0)),
 27: dict(fx=[L((0.4, 0.3), 0.08, 0.3, 16), BR(0.03)], ov=[C("Flughafen · nachts")], sfx=[("air-hiss-01", 0.3, 0.2)], drift=(0.3, 0)),
 28: dict(fx=[PU((0.5, 0.65), 0.1, 0.3, 1.5)], ov=[C("Wall Street · Maklerkonten")], sfx=[("coin-dropped-on-wooden-table-01", 1.0, 0.3)], drift=(0, -0.3)),
 29: _M,
 30: dict(fx=[L((0.3, 0.3), 0.08, 0.3, 17), SNOW(0.3)], ov=[C("Schweiz · Italien · Türkei: über 60 Mio. $")], sfx=[("door-lock-01", 0.6, 0.3)], drift=(0.3, 0)),
 31: _M,
 32: dict(fx=[SM((0.6, 0.4), 0.7, 0.3), L((0.5, 0.15), 0.08, 0.35, 18)], ov=[CL(0.0, 2.4, dir=1, y0=1979, y1=1980, center=(1450, 470)), C("FBI · 1980")], sfx=[("paper-fabric-card-flip-06", 0.8, 0.25)], drift=(-0.3, 0)),
 33: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 19), BR(0.03)], ov=[C("1982 · FBI darf gegen Drogenhändler ermitteln")], sfx=[], drift=(0.3, 0)),
 34: dict(fx=[PU((0.3, 0.35), 0.1, 0.3, 1.5), L((0.7, 0.3), 0.08, 0.3, 20)], ov=[C("ein Dachboden in Queens")], sfx=[("footsteps-stone-01", 0.3, 0.25)], drift=(0, -0.3)),
 35: dict(fx=[TL([(0.9, 0.2), (0.5, 0.2), (0.45, 0.25)], 0.0, 2.8)], ov=[], sfx=[("scroll-unroll-01", 1.6, 0.25)], drift=(-0.3, 0)),
 36: dict(fx=[PU((0.35, 0.4), 0.1, 0.3, 1.4), L((0.5, 0.15), 0.08, 0.3, 21)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 3 – Käse und Tomaten
 37: _M,
 38: dict(fx=[SM((0.5, 0.85), 0.9, 0.35), L((0.6, 0.2), 0.08, 0.3, 22)], ov=[C("Münztelefone · sizilianischer Dialekt")], sfx=[("coin-dropped-on-wooden-table-01", 0.3, 0.15)], drift=(-0.3, 0)),
 39: _M,
 40: dict(fx=[PU((0.6, 0.3), 0.12, 0.3, 1.5)], ov=[HL("CODEWORT FÜR HEROIN", 2.2, scale=0.8, **HLC)], sfx=[], drift=(0.3, 0)),
 41: _M,
 42: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 23), BR(0.03)], ov=[C("7 FBI-Außenstellen · rund 10 Länder")], sfx=[], drift=(0, -0.3)),
 43: dict(fx=[L((0.4, 0.15), 0.08, 0.3, 24)], ov=[C("Palermo · Giovanni Falcone")], sfx=[], drift=(-0.3, 0)),
 44: dict(fx=[SH(-0.2), BR(0.04)], ov=[C("April 1984")], sfx=[("iron-gate-01", 0.2, 0.3)], drift=(0.3, 0)),
 45: _M,
 46: dict(fx=[L((0.5, 0.2), 0.06, 0.3, 25)], ov=[C("Madrid · 8. April 1984")], sfx=[("footsteps-stone-01", 0.2, 0.3)], drift=(0, -0.3)),
 47: dict(fx=[TL([(0.1, 0.3), (0.35, 0.4), (0.38, 0.38)], 0.0, 2.4)], ov=[("bubble", 0.8, None, dict(lines=["Paulo Alves Balboa."], pos=(900, 70)))], sfx=[], drift=(0.3, 0)),
 48: _M,
 49: dict(fx=[FL([(0.8, (0.4, 0.4)), (2.4, (0.6, 0.45))]), BR(0.03)], ov=[C("USA · 9. April 1984"), HL("FAST 30 FESTNAHMEN", 3.4, scale=0.8, **HLC)], sfx=[("car-door-opening-and-closing-01", 0.5, 0.3)], drift=(-0.3, 0)),
 50: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 26), BR(0.03)], ov=[], sfx=[("cardboard-box-close-01", 1.0, 0.25)], drift=(0, -0.3)),
 # Kapitel 4 – Der längste Prozess
 51: dict(fx=[FL([(1.0, (0.3, 0.7)), (2.6, (0.7, 0.7))])], ov=[CL(0.0, 2.4, dir=1, y0=1984, y1=1985, center=(1450, 470)), C("Manhattan · Herbst 1985")], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.25)], drift=(0.3, 0)),
 52: dict(fx=[FL([(1.4, (0.5, 0.4))])], ov=[C("Ankläger Louis Freeh · Chef Rudolph Giuliani")], sfx=[("office-camera-08", 1.4, 0.3)], drift=(-0.3, 0)),
 53: dict(fx=[L((0.3, 0.2), 0.08, 0.35, 27), BR(0.03)], ov=[C("anonyme Geschworene")], sfx=[], drift=(0, -0.3)),
 54: dict(fx=[L((0.5, 0.1), 0.08, 0.3, 28)], ov=[C("Kronzeuge Tommaso Buscetta")], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.2)], drift=(0.3, 0)),
 55: dict(fx=[PU((0.3, 0.4), 0.1, 0.3, 1.5)], ov=[C("Joe Pistone alias „Donnie Brasco“")], sfx=[], drift=(-0.3, 0)),
 56: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 29)], ov=[("bubble", 0.6, None, dict(lines=["Abhörprotokoll,", "vorgelesen im Saal"], pos=(1000, 60)))], sfx=[("paper-fabric-card-flip-06", 0.4, 0.25)], drift=(0.3, 0)),
 57: dict(fx=[PU((0.5, 0.5), 0.1, 0.3, 1.4), BR(0.03)], ov=[C("rund 300 Zeugen der Anklage")], sfx=[("cardboard-box-close-01", 0.6, 0.25)], drift=(0, -0.3)),
 58: dict(fx=[SNOW(0.45), L((0.5, 0.4), 0.08, 0.35, 30)], ov=[C("Brooklyn · Dezember 1986"), HL("ANGEKLAGTER TOT AUFGEFUNDEN", 3.6, scale=0.7, **HLC)], sfx=[], drift=(-0.3, 0)),
 59: dict(fx=[SH(-0.2), L((0.4, 0.3), 0.08, 0.35, 31)], ov=[C("Greenwich Village · Februar 1987")], sfx=[], drift=(0.3, 0)),
 60: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 32), BR(0.03)], ov=[C("2. März 1987")], sfx=[("paper-fabric-card-flip-06", 2.0, 0.25)], drift=(0, -0.3)),
 61: dict(fx=[L((0.4, 0.2), 0.08, 0.35, 33)], ov=[HL("SCHULDIG", 0.4, scale=0.95, **HLC)], sfx=[("hammer-01", 0.2, 0.25)], drift=(-0.3, 0)),
 62: _M,
 63: dict(fx=[FL([(0.5, (0.3, 0.4)), (1.4, (0.7, 0.4))])], ov=[("bubble", 0.8, None, dict(lines=["Ein gewaltiger Sieg."], pos=(1000, 60)))], sfx=[("office-camera-08", 0.5, 0.3)], drift=(0.3, 0)),
 64: _M,
 65: dict(fx=[L((0.4, 0.75), 0.06, 0.4, 34), BR(0.03)], ov=[C("Palermo · 23. Mai 1992")], sfx=[], drift=(0, -0.3)),
 66: dict(fx=[L((0.75, 0.25), 0.08, 0.35, 35)], ov=[CL(0.0, 2.4, dir=1, y0=1987, y1=2004, center=(1450, 470))], sfx=[], drift=(-0.3, 0)),
 67: dict(fx=[PU((0.5, 0.5), 0.1, 0.3, 1.5), L((0.3, 0.15), 0.08, 0.3, 36)], ov=[C("Peppino Impastato · ermordet 1978")], sfx=[], drift=(0.3, 0)),
 68: dict(fx=[L((0.3, 0.3), 0.08, 0.4, 37), BR(0.03)], ov=[], sfx=[], drift=(0, -0.3)),
 69: _M,
 70: dict(fx=[L((0.5, 0.25), 0.08, 0.4, 38), BR(0.03, 4.0)], ov=[C("Abonnieren · Glocke aktivieren", a=1.0, size=64)], sfx=[("paper-fabric-crumple-36", 0.5, 0.25), ("cinematic-boom-01", 7.2, 1.6)], drift=(0.3, 0)),
}
CHAPTERS = {9: ("KAPITEL 1", "DER ONKEL AUS CINISI", 2), 26: ("KAPITEL 2", "DAS GELD IM KOFFER", 3), 37: ("KAPITEL 3", "KÄSE UND TOMATEN", 4), 51: ("KAPITEL 4", "DER LÄNGSTE PROZESS", 5)}
PRE = {4: 0.5, 12: 0.5, 18: 0.6, 24: 0.4, 40: 0.6, 48: 0.6, 49: 0.4, 58: 0.6, 61: 0.6, 62: 0.4, 65: 0.5}
