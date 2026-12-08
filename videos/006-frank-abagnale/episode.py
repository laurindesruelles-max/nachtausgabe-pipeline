"""Episode 006 – Frank Abagnale: die erfundene Hochstapler-Legende. Panel-Effekte, Overlays, Geräusche, Kapitel, 2D-Motion-Clips.
Zeiten in Overlays/SFX sind Sekunden relativ zum Sprechbeginn des Panels.
MOTION (Pflicht, mind. 8): Zeilen ohne KI-Panel, der Clip zeigt die Grafik in einem Panel auf der Comicseite.
Schlagzeilen-Sound newspaper-slap-01 (von Laurin freigegeben 29.11.2026)."""
from engine import *

TITLE_AFTER = 8
TITLE_LINES = ["FRANK ABAGNALE", "DIE ERFUNDENE LEGENDE"]
TWIST = 31
N_PANELS = 67
FIRST_CHAPTER_LABEL = "Der Pilot in der Flughafenhalle"
EXTRA_LINE = "EXTRABLATT  ·  DER GROSSE SCHWINDEL"
CH_PAUSE = 3.0
FLIP_GAP = 1.25
HEADLINE_SFX = "newspaper-slap-01"
DUCK = 0.62          # Musik unter Sprache >= 16 dB unter der Stimme (Laurin 24.11.2026)

MOTION = {
 9: ("map", dict(label="NEW YORK · APRIL 1948", view=[-73.95, 40.8, 9000], pins=[dict(lonlat=[-73.87, 40.84], label="DIE BRONX"), dict(lonlat=[-73.98, 40.76], label="MANHATTAN")], threads="none")),
 15: ("flow", dict(label="DIE MASCHE · LAUT BUCH", nodes=[dict(icon="badge", label="Uniform"), dict(icon="eye", label="Gratis im Cockpit"),
                                                          dict(icon="bank", label="Hotelkasse"), dict(icon="money", label="Falscher Scheck")])),
 19: ("counter", dict(label="DIE LEGENDE · LAUT BUCH", value=2.5, dec=1, suffix=" MIO. $", items="money", caption="26 LÄNDER")),
 28: ("flip", dict(teaser="Pilot. Arzt. Anwalt ...", front=dict(icon="badge", title="F. ABAGNALE"), back=dict(title="HÄFTLING 25367", sub="Great Meadow · ab Juli 1965"), at=2.0)),
 30: ("stack", dict(label="ZWEI VERSIONEN", cards=[["DAS BUCH", "Pilot über den Wolken"], ["DIE AKTEN", "Häftling in New York"]], symbol="?", question="Welche stimmt?")),
 36: ("counter", dict(label="BATON ROUGE · 1969 · LAUT LOGAN", value=1200, suffix=" $", items="money", caption="VON DER GASTFAMILIE")),
 41: ("map", dict(label="SEPTEMBER 1969", view=[8.0, 50.0, 1400], pins=[dict(lonlat=[13.0, 55.6], label="MALMÖ"), dict(lonlat=[3.88, 43.61], label="MONTPELLIER"),
                                                                    dict(lonlat=[2.90, 42.70], label="PERPIGNAN")], threads="chain")),
 47: ("counter", dict(label="DAS URTEIL · PAN-AM-SCHECKS", value=1500, prefix="< ", suffix=" $", items="money", caption="NICHT 2,5 MILLIONEN")),
 50: ("bars", dict(label="1971", title="DAS STRAFMASS", unit=" J.", bars=[["Schecks", 10, True], ["Flucht", 2, True]])),
 61: ("counter", dict(label="PRO VORTRAG · LAUT BERICHTEN", value=30000, prefix="BIS ", suffix=" $", items="money", caption="HONORAR")),
 66: ("stack", dict(label="DREI DEUTUNGEN", cards=[["DER BETRÜGER", "echte Schecks, echte Opfer"], ["DER ERZÄHLER", "eine Legende für Millionen"], ["DAS PUBLIKUM", "kaum jemand prüft nach"]], symbol="?", question="Was glaubst du?")),
}
_M = dict(fx=[], ov=[], sfx=[], drift=(0, 0))
HLC = dict(center=(W / 2, 880))

P = {
 1: dict(fx=[L((0.45, 0.12), 0.08, 0.3, 1), BR(0.03, 1.2)], ov=[C("Frank Abagnale · der Pilot?", size=56, big=True)], sfx=[("footsteps-stone-01", 0.2, 0.25)], drift=(-0.3, 0)),
 2: dict(fx=[PU((0.4, 0.2), 0.1, 0.3, 1.6)], ov=[WA("FRANK ABAGNALE", "DER PILOT", "16 JAHRE?", (0.3, 0.02, 0.62, 0.72), 1.6, center=(1450, 560))], sfx=[], drift=(0.3, 0)),
 3: dict(fx=[L((0.15, 0.2), 0.08, 0.3, 2), BR(0.03)], ov=[C("Pilot · Arzt · Anwalt")], sfx=[], drift=(0, -0.3)),
 4: dict(fx=[PU((0.3, 0.3), 0.12, 0.3, 1.5), L((0.3, 0.2), 0.1, 0.35, 3)], ov=[], sfx=[("paper-fabric-crumple-36", 0.3, 0.2)], drift=(-0.3, 0)),
 5: dict(fx=[TL([(0.9, 0.2), (0.5, 0.6), (0.4, 0.72)], 0.3, 2.8), L((0.42, 0.42), 0.08, 0.35, 4)], ov=[HL("EINE HÄFTLINGSNUMMER", 3.4, scale=0.8, **HLC)], sfx=[("scroll-unroll-01", 0.4, 0.25)], drift=(0.3, 0)),
 6: dict(fx=[PU((0.75, 0.25), 0.1, 0.3, 1.5), BR(0.03)], ov=[], sfx=[], drift=(0, -0.3)),
 7: dict(fx=[L((0.5, 0.1), 0.1, 0.35, 5), FL([(1.5, (0.3, 0.5))])], ov=[], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.2)], drift=(-0.3, 0)),
 8: dict(fx=[SM((0.5, 0.4), 0.8, 0.3), L((0.5, 0.3), 0.08, 0.35, 6)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 1 – Die Legende
 9: _M,
 10: dict(fx=[L((0.6, 0.15), 0.08, 0.3, 7), BR(0.03)], ov=[C("Mount Vernon · bei New York")], sfx=[("door-close-01", 2.6, 0.25)], drift=(-0.3, 0)),
 11: dict(fx=[PU((0.5, 0.2), 0.1, 0.3, 1.5)], ov=[C("laut Abagnale: 3.400 $")], sfx=[("coin-dropped-on-wooden-table-01", 1.4, 0.25)], drift=(0.3, 0)),
 12: dict(fx=[SM((0.3, 0.85), 0.8, 0.3), L((0.7, 0.3), 0.08, 0.3, 8)], ov=[C("Manhattan · laut seinem Buch")], sfx=[("footsteps-concrete-03", 0.3, 0.25)], drift=(0, -0.3)),
 13: dict(fx=[BR(0.03), PU((0.5, 0.5), 0.1, 0.25, 1.4)], ov=[], sfx=[], drift=(-0.3, 0)),
 14: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 9), BR(0.03)], ov=[C("Gast im Cockpit")], sfx=[("air-hiss-01", 0.3, 0.15)], drift=(0.3, 0)),
 15: _M,
 16: dict(fx=[L((0.3, 0.15), 0.08, 0.35, 10)], ov=[C("Georgia · Kinderstation · laut Abagnale")], sfx=[("footsteps-stone-01", 0.3, 0.2)], drift=(0, -0.3)),
 17: dict(fx=[PU((0.5, 0.4), 0.1, 0.3, 1.5), BR(0.03)], ov=[C("Louisiana · angeblich Anwalt")], sfx=[("paper-fabric-card-flip-06", 1.2, 0.2)], drift=(-0.3, 0)),
 18: dict(fx=[L((0.7, 0.2), 0.08, 0.3, 11)], ov=[C("Utah · angeblich Dozent")], sfx=[], drift=(0.3, 0)),
 19: _M,
 20: dict(fx=[SM((0.6, 0.3), 0.8, 0.3), L((0.7, 0.2), 0.08, 0.35, 12)], ov=[], sfx=[], drift=(0, -0.3)),
 21: dict(fx=[RAIN(0.35), L((0.75, 0.25), 0.08, 0.35, 13)], ov=[C("Frankreich · 1969")], sfx=[("ambience-rain-03", 0.0, 0.15), ("car-door-opening-and-closing-01", 2.0, 0.25)], drift=(-0.3, 0)),
 22: dict(fx=[L((0.5, 0.75), 0.06, 0.35, 14), PU((0.45, 0.6), 0.1, 0.3, 1.5)], ov=[C("so erzählt er es")], sfx=[("air-hiss-01", 0.2, 0.2)], drift=(0.3, 0)),
 23: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 15), BR(0.03)], ov=[], sfx=[], drift=(0, -0.3)),
 24: dict(fx=[TL([(0.1, 0.2), (0.45, 0.5), (0.5, 0.5)], 0.0, 2.4)], ov=[], sfx=[], drift=(-0.3, 0)),
 # Kapitel 2 – Häftling Nummer 25367
 25: dict(fx=[L((0.75, 0.4), 0.08, 0.35, 16)], ov=[CL(0.0, 2.4, dir=1, y0=1980, y1=2020, center=(1450, 470)), WA("ALAN LOGAN", "DER AUTOR", "2020", (0.25, 0.05, 0.6, 0.7), 2.8, center=(1450, 560))], sfx=[], drift=(0.3, 0)),
 26: dict(fx=[FL([(2.2, (0.5, 0.4))]), BR(0.03)], ov=[CL(0.0, 2.2, dir=-1, y0=2020, y1=1965, center=(1450, 470)), C("New York · 1965")], sfx=[("office-camera-08", 2.2, 0.3)], drift=(0, -0.3)),
 27: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 17)], ov=[C("Juli 1965 · drei Jahre Haft")], sfx=[("hammer-01", 2.4, 0.25)], drift=(-0.3, 0)),
 28: _M,
 29: dict(fx=[SNOW(0.45), PU((0.6, 0.4), 0.1, 0.3, 1.5)], ov=[C("Great Meadow · bis 24.12.1968")], sfx=[("iron-gate-01", 0.4, 0.3)], drift=(0.3, 0)),
 30: _M,
 31: dict(fx=[SH(-0.25), L((0.5, 0.2), 0.08, 0.35, 18)], ov=[HL("ZELLE STATT COCKPIT", 1.6, scale=0.85, **HLC)], sfx=[("keys-jingling-01", 0.3, 0.2)], drift=(-0.3, 0)),
 32: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 19), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=1968, y1=1969, center=(1450, 470)), C("Anfang 1969")], sfx=[], drift=(0, -0.3)),
 33: dict(fx=[L((0.3, 0.2), 0.06, 0.35, 20), PU((0.6, 0.3), 0.1, 0.25, 1.5)], ov=[C("New Orleans")], sfx=[("footsteps-concrete-03", 0.2, 0.2)], drift=(0.3, 0)),
 34: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 21), BR(0.03)], ov=[C("Baton Rouge · Louisiana")], sfx=[("glass-clink-01", 1.8, 0.2)], drift=(-0.3, 0)),
 35: dict(fx=[TL([(0.9, 0.3), (0.5, 0.6), (0.4, 0.62)], 0.8, 2.6)], ov=[], sfx=[("paper-fabric-crumple-36", 2.6, 0.25)], drift=(0.3, 0)),
 36: _M,
 37: dict(fx=[L((0.5, 0.2), 0.08, 0.35, 22), SM((0.6, 0.3), 0.6, 0.25)], ov=[], sfx=[], drift=(0, -0.3)),
 38: dict(fx=[FL([(0.8, (0.5, 0.4)), (2.4, (0.4, 0.4))])], ov=[C("Baton Rouge · 14. Februar 1969"), HL("FESTNAHME", 3.2, scale=0.9, **HLC)], sfx=[("door-lock-01", 0.5, 0.3)], drift=(-0.3, 0)),
 39: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 23), BR(0.03)], ov=[C("Juni 1969 · zwölf Jahre Bewährung")], sfx=[("hammer-01", 1.0, 0.25)], drift=(0.3, 0)),
 40: dict(fx=[PU((0.7, 0.3), 0.1, 0.3, 1.5), L((0.3, 0.3), 0.08, 0.3, 24)], ov=[C("Flucht nach Europa")], sfx=[], drift=(0, -0.3)),
 # Kapitel 3 – Die echte Jagd
 41: _M,
 42: dict(fx=[L((0.5, 0.1), 0.06, 0.35, 25)], ov=[C("Perpignan · rund drei Monate Haft")], sfx=[("iron-gate-01", 0.3, 0.25)], drift=(-0.3, 0)),
 43: dict(fx=[SNOW(0.4), L((0.5, 0.2), 0.08, 0.3, 26)], ov=[C("Malmö · zwei Monate Haft · acht Jahre Einreiseverbot")], sfx=[("hammer-01", 2.2, 0.2)], drift=(0.3, 0)),
 44: dict(fx=[BR(0.03), PU((0.6, 0.3), 0.1, 0.3, 1.5)], ov=[C("Juni 1970 · abgeschoben")], sfx=[("air-hiss-01", 0.3, 0.2)], drift=(0, -0.3)),
 45: dict(fx=[L((0.7, 0.15), 0.06, 0.3, 27), BR(0.03)], ov=[C("Arizona · 1970")], sfx=[], drift=(-0.3, 0)),
 46: dict(fx=[PU((0.45, 0.5), 0.1, 0.3, 1.5)], ov=[C("zehn Schecks · fünf Bundesstaaten")], sfx=[("empty-banknote-counter-01", 1.4, 0.2)], drift=(0.3, 0)),
 47: _M,
 48: dict(fx=[FL([(1.6, (0.5, 0.4))]), L((0.2, 0.3), 0.08, 0.3, 28)], ov=[C("Georgia · 2. November 1970")], sfx=[("car-door-opening-and-closing-01", 0.4, 0.25)], drift=(0, -0.3)),
 49: dict(fx=[L((0.5, 0.1), 0.1, 0.4, 29), SM((0.3, 0.6), 0.6, 0.2)], ov=[C("vier Tage später: New York")], sfx=[("door-close-01", 0.3, 0.25)], drift=(-0.3, 0)),
 50: _M,
 51: dict(fx=[L((0.7, 0.2), 0.08, 0.3, 30), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=1971, y1=1974, center=(1450, 470)), C("Virginia · Februar 1974")], sfx=[("iron-gate-01", 2.4, 0.25)], drift=(0.3, 0)),
 52: dict(fx=[FL([(1.0, (0.3, 0.4))]), L((0.6, 0.3), 0.08, 0.3, 31)], ov=[C("Texas · 1974")], sfx=[("cardboard-box-close-01", 1.0, 0.25)], drift=(0, -0.3)),
 53: dict(fx=[L((0.5, 0.2), 0.08, 0.35, 32)], ov=[WA("JAVIER LEIVA", "DER JOURNALIST", "2022", (0.25, 0.05, 0.6, 0.7), 1.0, center=(1450, 560))], sfx=[], drift=(-0.3, 0)),
 54: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 33), PU((0.65, 0.4), 0.1, 0.3, 1.5)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 4 – Die zweite Karriere
 55: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 34), BR(0.03)], ov=[C("ab 1975 · Berater für Banken")], sfx=[("paper-fabric-card-flip-06", 1.4, 0.2)], drift=(-0.3, 0)),
 56: dict(fx=[FL([(0.8, (0.2, 0.3)), (2.6, (0.8, 0.3))])], ov=[], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.22)], drift=(0.3, 0)),
 57: dict(fx=[SM((0.5, 0.3), 0.8, 0.3), L((0.3, 0.2), 0.08, 0.3, 35)], ov=[C("San Francisco · Oklahoma · 1978")], sfx=[("paper-fabric-card-flip-06", 2.0, 0.2)], drift=(0, -0.3)),
 58: dict(fx=[TL([(0.1, 0.8), (0.4, 0.75), (0.35, 0.78)], 0.0, 2.4)], ov=[], sfx=[], drift=(-0.3, 0)),
 59: dict(fx=[L((0.5, 0.3), 0.08, 0.35, 36), BR(0.03)], ov=[C("1980 · das Buch · Filmrechte 250.000 $")], sfx=[], drift=(0.3, 0)),
 60: dict(fx=[FL([(0.6, (0.3, 0.6)), (1.4, (0.7, 0.6)), (2.6, (0.5, 0.6))])], ov=[C("2002 · Kinostart")], sfx=[("office-camera-08", 0.6, 0.3)], drift=(0, -0.3)),
 61: _M,
 62: dict(fx=[SH(-0.2), L((0.5, 0.2), 0.08, 0.35, 37)], ov=[HL("NIE AUF DER LISTE", 1.6, scale=0.85, **HLC)], sfx=[], drift=(-0.3, 0)),
 63: dict(fx=[L((0.2, 0.3), 0.08, 0.35, 38), PU((0.6, 0.4), 0.1, 0.3, 1.4)], ov=[CL(0.0, 2.2, dir=1, y0=2002, y1=2022, center=(1450, 470)), C("Las Vegas · Juni 2022")], sfx=[], drift=(0.3, 0)),
 64: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 39), BR(0.03)], ov=[HL("ABAGNALE BESTREITET", 0.6, scale=0.85, **HLC)], sfx=[], drift=(0, -0.3)),
 65: dict(fx=[L((0.5, 0.7), 0.06, 0.4, 40), BR(0.03)], ov=[], sfx=[("air-hiss-01", 2.0, 0.15)], drift=(-0.3, 0)),
 66: _M,
 67: dict(fx=[L((0.5, 0.15), 0.08, 0.4, 41), BR(0.03, 4.0)], ov=[C("Abonnieren · Glocke aktivieren", a=1.0, size=64)], sfx=[("footsteps-concrete-03", 0.3, 0.2), ("cinematic-boom-01", 7.2, 1.6)], drift=(0.3, 0)),
}
CHAPTERS = {9: ("KAPITEL 1", "DIE LEGENDE", 2), 25: ("KAPITEL 2", "HÄFTLING 25367", 3), 41: ("KAPITEL 3", "DIE ECHTE JAGD", 4), 55: ("KAPITEL 4", "DIE ZWEITE KARRIERE", 5)}
PRE = {5: 0.5, 24: 0.5, 28: 0.6, 31: 0.5, 38: 0.4, 47: 0.6, 53: 0.4, 62: 0.5, 64: 0.4, 65: 0.5}
