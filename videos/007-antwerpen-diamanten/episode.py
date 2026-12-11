"""Episode 007 – Der Diamantenraub von Antwerpen (2003). Panel-Effekte, Overlays, Geräusche, Kapitel, 2D-Motion-Clips.
Zeiten in Overlays/SFX sind Sekunden relativ zum Sprechbeginn des Panels.
MOTION (Pflicht, mind. 8): Zeilen ohne KI-Panel, der Clip zeigt die Grafik in einem Panel auf der Comicseite.
Schlagzeilen-Sound newspaper-slap-01 (von Laurin freigegeben 29.11.2026)."""
from engine import *

TITLE_AFTER = 8
TITLE_LINES = ["DER DIAMANTENRAUB", "VON ANTWERPEN"]
TWIST = 46
N_PANELS = 66
FIRST_CHAPTER_LABEL = "Der offene Tresor"
EXTRA_LINE = "EXTRABLATT  ·  DER COUP DES JAHRHUNDERTS"
CH_PAUSE = 3.0
FLIP_GAP = 1.25
HEADLINE_SFX = "newspaper-slap-01"
DUCK = 0.62          # Musik unter Sprache >= 16 dB unter der Stimme (Laurin 24.11.2026)

MOTION = {
 9: ("map", dict(label="BELGIEN · ANTWERPEN", view=[4.6, 50.9, 2600], pins=[dict(lonlat=[4.40, 51.22], label="ANTWERPEN"), dict(lonlat=[4.35, 50.85], label="BRÜSSEL")], threads="none")),
 15: ("flip", dict(teaser="Der neue Mieter ...", front=dict(icon="person", title="EDELSTEINHÄNDLER?"), back=dict(title="L. NOTARBARTOLO", sub="Mieter seit November 2000"), at=1.2)),
 19: ("grid", dict(label="DER TRESOR · LAUT WIRED", n=10, icon="lock", value=10, suffix=" EBENEN", caption="ZAHLENSCHLOSS · MAGNETFELD · WÄRME · LICHT", hot=10)),
 24: ("stack", dict(label="DIE SCHULE VON TURIN", cards=[["DAS GENIE", ""], ["DAS MONSTER", ""], ["SPEEDY", ""], ["DER KÖNIG DER SCHLÜSSEL", "unbekannt"]], symbol="?", question="Wer ist der vierte Mann?")),
 29: ("stack", dict(label="ZWEI VERSIONEN", cards=[["DIE POLIZEI", "Nachschlüssel zur Garage"], ["NOTARBARTOLO", "über einen Balkon"]], symbol="?", question="Wie kamen sie ins Haus?")),
 30: ("flow", dict(label="DIE TRICKS · LAUT NOTARBARTOLO", nodes=[dict(icon="eye", label="Wärme: Haarspray"), dict(icon="eye", label="Licht: Klebeband"),
                                                                  dict(icon="lock", label="Magnet: Aluplatte"), dict(icon="doc", label="Tresor offen")])),
 36: ("counter", dict(label="GEÖFFNETE FÄCHER · BERICHTE 2003", value=123, suffix=" FÄCHER", items="none", caption="SPÄTERE ZÄHLUNG: 109")),
 41: ("bars", dict(label="DIE BEUTE · SCHÄTZUNGEN", title="WIE VIEL WAR ES?", unit=" MIO. $", bars=[["Höchste Schätzung", 500, False], ["Häufige Schätzung", 100, False], ["Notarbartolo", 20, True]])),
 43: ("map", dict(label="DER MÜLLFUND · AN DER E19", view=[4.42, 51.04, 16000], pins=[dict(lonlat=[4.42, 51.21], label="ANTWERPEN"), dict(lonlat=[4.36, 50.86], label="BRÜSSEL")], threads="chain")),
 46: ("flip", dict(teaser="Eine zerrissene Rechnung ...", front=dict(icon="doc", title="RECHNUNG"), back=dict(title="L. NOTARBARTOLO", sub="Name auf der Rechnung"), at=1.6)),
 54: ("bars", dict(label="ANTWERPEN · MAI 2005", title="DAS URTEIL", unit=" J.", bars=[["Notarbartolo", 10, True], ["Das Genie", 5, False], ["Das Monster", 5, False], ["Speedy", 5, False]])),
 57: ("counter", dict(label="ITALIEN · 2009", value=21, suffix=" UMSCHLÄGE", items="none", caption="LAUT ANWALT: INDUSTRIEDIAMANTEN")),
 58: ("map", dict(label="JANUAR 2013 · FLUGHAFEN PARIS", view=[5.0, 47.2, 2200], pins=[dict(lonlat=[2.55, 49.01], label="PARIS"), dict(lonlat=[7.69, 45.07], label="TURIN")], threads="none")),
 65: ("stack", dict(label="DREI DEUTUNGEN", cards=[["VERKAUFT", "längst zu Geld gemacht"], ["VERSTECKT", "irgendwo gelagert"], ["ÜBERSCHÄTZT", "Beute viel kleiner"]], symbol="?", question="Was glaubst du?")),
}
_M = dict(fx=[], ov=[], sfx=[], drift=(0, 0))
HLC = dict(center=(W / 2, 880))

P = {
 1: dict(fx=[L((0.6, 0.12), 0.08, 0.3, 1), TL([(0.1, 0.5), (0.5, 0.6), (0.62, 0.55)], 0.4, 3.0)], ov=[C("Antwerpen · Montag, 17. Februar 2003", size=56, big=True)], sfx=[("footsteps-stone-01", 0.2, 0.22)], drift=(0.3, 0)),
 2: dict(fx=[L((0.5, 0.1), 0.1, 0.35, 2), BR(0.03)], ov=[C("Diamantenraub von Antwerpen")], sfx=[("paper-fabric-crumple-36", 1.6, 0.2)], drift=(-0.3, 0)),
 3: dict(fx=[PU((0.7, 0.75), 0.1, 0.3, 1.5), L((0.3, 0.2), 0.08, 0.3, 3)], ov=[C("Diamantenzentrum · zwei Etagen unter der Erde")], sfx=[], drift=(0, -0.3)),
 4: dict(fx=[FL([(0.4, (0.75, 0.3))]), BR(0.03)], ov=[HL("KEIN ALARM", 2.6, scale=0.8, **HLC)], sfx=[], drift=(0.3, 0)),
 5: dict(fx=[PU((0.5, 0.5), 0.12, 0.3, 1.4), L((0.45, 0.15), 0.08, 0.3, 4)], ov=[], sfx=[], drift=(-0.3, 0)),
 6: dict(fx=[TL([(0.9, 0.2), (0.6, 0.8), (0.66, 0.82)], 0.3, 2.8)], ov=[], sfx=[("scroll-unroll-01", 2.9, 0.22)], drift=(0, -0.3)),
 7: dict(fx=[L((0.3, 0.2), 0.08, 0.3, 5), BR(0.03)], ov=[], sfx=[], drift=(0.3, 0)),
 8: dict(fx=[L((0.85, 0.15), 0.1, 0.35, 6), SM((0.3, 0.8), 0.8, 0.25)], ov=[], sfx=[], drift=(-0.3, 0)),
 # Kapitel 1 – Der Mieter
 9: _M,
 10: dict(fx=[L((0.75, 0.3), 0.08, 0.3, 7), BR(0.03)], ov=[C("Diamantenviertel · am Hauptbahnhof")], sfx=[("footsteps-concrete-03", 0.3, 0.22)], drift=(0.3, 0)),
 11: dict(fx=[PU((0.5, 0.8), 0.1, 0.3, 1.5), L((0.4, 0.3), 0.08, 0.3, 8)], ov=[C("Büros oben · Tresor im Keller")], sfx=[], drift=(0, -0.3)),
 12: dict(fx=[L((0.55, 0.15), 0.1, 0.35, 9), BR(0.03)], ov=[C("ein Handschlag statt Vertrag")], sfx=[], drift=(-0.3, 0)),
 13: dict(fx=[RAIN(0.3), L((0.85, 0.2), 0.08, 0.3, 10)], ov=[C("November 2000")], sfx=[("keys-jingling-01", 2.4, 0.2), ("ambience-rain-03", 0.0, 0.12)], drift=(0.3, 0), rain=True),
 14: dict(fx=[L((0.5, 0.2), 0.08, 0.35, 11), PU((0.45, 0.5), 0.1, 0.25, 1.4)], ov=[C("Händler für Edelsteine? · Scheinfirma")], sfx=[], drift=(0, -0.3)),
 15: _M,
 16: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 12), BR(0.03)], ov=[C("ein eigenes Schließfach")], sfx=[("door-lock-01", 1.8, 0.22)], drift=(-0.3, 0)),
 17: dict(fx=[L((0.3, 0.15), 0.08, 0.3, 13)], ov=[CL(0.0, 2.4, dir=1, y0=2000, y1=2003, center=(1450, 470)), C("gut zwei Jahre · ein vertrautes Gesicht")], sfx=[("footsteps-stone-01", 0.4, 0.2)], drift=(0.3, 0)),
 18: dict(fx=[PU((0.5, 0.45), 0.14, 0.3, 1.3), L((0.5, 0.08), 0.08, 0.3, 14)], ov=[C("Stahltür · drei Tonnen · laut Wired")], sfx=[("iron-gate-01", 0.8, 0.22)], drift=(0, -0.3)),
 19: _M,
 20: dict(fx=[L((0.4, 0.1), 0.08, 0.35, 15), PU((0.25, 0.12), 0.06, 0.4, 2.0)], ov=[], sfx=[], drift=(-0.3, 0)),
 21: dict(fx=[TL([(0.1, 0.3), (0.45, 0.45), (0.42, 0.5)], 0.3, 2.6)], ov=[C("so erzählt es Notarbartolo")], sfx=[], drift=(0.3, 0)),
 22: dict(fx=[SM((0.6, 0.3), 0.8, 0.3), L((0.5, 0.1), 0.1, 0.35, 16)], ov=[C("Turin")], sfx=[("glass-clink-01", 1.5, 0.18)], drift=(0, -0.3)),
 23: dict(fx=[L((0.5, 0.1), 0.1, 0.35, 17), BR(0.03)], ov=[C("das Genie · das Monster · Speedy")], sfx=[("footsteps-concrete-03", 0.2, 0.2)], drift=(-0.3, 0)),
 24: _M,
 25: dict(fx=[TL([(0.1, 0.2), (0.5, 0.6), (0.52, 0.62)], 0.2, 2.6), PU((0.5, 0.6), 0.1, 0.3, 1.4)], ov=[HL("UNBEKANNT", 2.6, scale=0.8, **HLC)], sfx=[("keys-jingling-01", 0.6, 0.22)], drift=(0.3, 0)),
 # Kapitel 2 – Das Wochenende
 26: dict(fx=[SNOW(0.35), FL([(1.2, (0.4, 0.4)), (2.6, (0.7, 0.4))])], ov=[C("Samstag, 15. Februar 2003")], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.2)], drift=(0.3, 0)),
 27: dict(fx=[L((0.5, 0.25), 0.08, 0.35, 18), BR(0.03)], ov=[C("ein einziger Wachmann")], sfx=[("paper-fabric-card-flip-06", 1.4, 0.18)], drift=(-0.3, 0)),
 28: dict(fx=[TL([(0.5, 0.1), (0.45, 0.6), (0.5, 0.8)], 0.2, 3.0)], ov=[C("Samstagnacht")], sfx=[("footsteps-stone-01", 0.3, 0.25)], drift=(0, -0.3)),
 29: _M,
 30: _M,
 31: dict(fx=[L((0.5, 0.3), 0.08, 0.35, 19), PU((0.5, 0.55), 0.08, 0.3, 1.6)], ov=[C("laut Notarbartolo")], sfx=[], drift=(0.3, 0)),
 32: dict(fx=[TL([(0.9, 0.7), (0.55, 0.25), (0.5, 0.2)], 0.2, 2.8)], ov=[C("laut einem Ermittler")], sfx=[], drift=(-0.3, 0)),
 33: dict(fx=[TL([(0.1, 0.4), (0.5, 0.3), (0.85, 0.5)], 0.0, 3.2), L((0.5, 0.08), 0.06, 0.3, 20)], ov=[], sfx=[], drift=(0, -0.3)),
 34: dict(fx=[PU((0.5, 0.5), 0.12, 0.35, 2.2), L((0.3, 0.2), 0.08, 0.3, 21)], ov=[C("Stunde um Stunde")], sfx=[("impact-crate-break-08", 0.6, 0.15)], drift=(0.3, 0)),
 35: dict(fx=[PU((0.5, 0.6), 0.14, 0.35, 1.5), BR(0.03)], ov=[], sfx=[("coin-dropped-on-wooden-table-01", 1.2, 0.22)], drift=(-0.3, 0)),
 36: _M,
 37: dict(fx=[L((0.45, 0.65), 0.06, 0.35, 22), SM((0.4, 0.8), 0.8, 0.2)], ov=[C("Sonntag · Abfahrt")], sfx=[("car-door-opening-and-closing-01", 0.2, 0.25)], drift=(0, -0.3)),
 38: dict(fx=[FL([(0.6, (0.5, 0.4))]), BR(0.03)], ov=[C("Montag, 17. Februar 2003 · morgens")], sfx=[("door-close-01", 0.3, 0.22)], drift=(0.3, 0)),
 39: dict(fx=[TL([(0.1, 0.8), (0.5, 0.6), (0.55, 0.62)], 0.2, 2.6), FL([(3.4, (0.5, 0.5))])], ov=[], sfx=[("office-camera-08", 3.4, 0.25)], drift=(-0.3, 0)),
 40: dict(fx=[PU((0.5, 0.5), 0.15, 0.35, 1.3), L((0.5, 0.1), 0.08, 0.3, 23)], ov=[C("Schätzung")], sfx=[], drift=(0, -0.3)),
 41: _M,
 42: dict(fx=[FL([(0.8, (0.3, 0.4)), (2.2, (0.6, 0.4))]), L((0.5, 0.1), 0.08, 0.3, 24)], ov=[], sfx=[("office-camera-08", 0.8, 0.22)], drift=(0.3, 0)),
 # Kapitel 3 – Das Salamibrot
 43: _M,
 44: dict(fx=[L((0.7, 0.2), 0.06, 0.3, 25), BR(0.03)], ov=[C("ein Wald an der Autobahn E19")], sfx=[("footsteps-concrete-03", 0.2, 0.2)], drift=(-0.3, 0)),
 45: dict(fx=[TL([(0.1, 0.3), (0.5, 0.6), (0.7, 0.7)], 0.3, 2.8)], ov=[], sfx=[("paper-fabric-crumple-36", 0.4, 0.22)], drift=(0.3, 0)),
 46: _M,
 47: dict(fx=[L((0.5, 0.12), 0.1, 0.35, 26), PU((0.5, 0.6), 0.1, 0.25, 1.5)], ov=[C("Fetzen für Fetzen")], sfx=[("paper-fabric-card-flip-06", 0.8, 0.2)], drift=(0, -0.3)),
 48: dict(fx=[PU((0.5, 0.5), 0.12, 0.3, 1.4), L((0.5, 0.2), 0.08, 0.3, 27)], ov=[C("laut mehreren Berichten")], sfx=[], drift=(-0.3, 0)),
 49: dict(fx=[L((0.8, 0.4), 0.06, 0.35, 28), BR(0.04, 2.2)], ov=[C("so erzählt es Notarbartolo"), ("bubble", 2.4, None, dict(lines=["Weg mit den Säcken!"], pos=(860, 60)))], sfx=[], drift=(0.3, 0)),
 50: dict(fx=[L((0.3, 0.2), 0.08, 0.3, 29), BR(0.03)], ov=[C("Freitag, 21. Februar 2003")], sfx=[("phone-ring-01", 2.6, 0.2)], drift=(0, -0.3)),
 51: dict(fx=[FL([(0.5, (0.3, 0.4)), (1.1, (0.7, 0.4)), (2.2, (0.5, 0.4))])], ov=[HL("FESTGENOMMEN", 0.9, scale=0.85, **HLC)], sfx=[("office-camera-08", 0.5, 0.25), ("car-door-opening-and-closing-01", 3.0, 0.2)], drift=(-0.3, 0)),
 52: dict(fx=[SH(-0.25), L((0.8, 0.3), 0.06, 0.3, 30)], ov=[], sfx=[("keys-jingling-01", 3.6, 0.2)], drift=(0.3, 0)),
 # Kapitel 4 – Die verschwundenen Diamanten
 53: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 31), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=2003, y1=2005, center=(1450, 470)), C("Antwerpen · Mai 2005")], sfx=[("hammer-01", 3.0, 0.22)], drift=(0, -0.3)),
 54: _M,
 55: dict(fx=[TL([(0.9, 0.2), (0.5, 0.5), (0.5, 0.55)], 0.2, 2.6)], ov=[HL("BEUTE VERSCHWUNDEN", 2.4, scale=0.8, **HLC)], sfx=[], drift=(-0.3, 0)),
 56: dict(fx=[L((0.8, 0.15), 0.08, 0.3, 32), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=2005, y1=2009, center=(1450, 470)), C("Italien · 2009")], sfx=[("car-door-opening-and-closing-01", 2.6, 0.2)], drift=(0.3, 0)),
 57: _M,
 58: _M,
 59: dict(fx=[L((0.5, 0.1), 0.08, 0.3, 33), BR(0.03)], ov=[CL(0.0, 2.0, dir=1, y0=2013, y1=2017, center=(1450, 470)), C("2017 · wieder frei")], sfx=[("iron-gate-01", 0.4, 0.25)], drift=(0, -0.3)),
 60: dict(fx=[PU((0.7, 0.5), 0.1, 0.3, 1.5), L((0.3, 0.2), 0.08, 0.3, 34)], ov=[C("seine Version · unbelegt")], sfx=[], drift=(-0.3, 0)),
 61: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 35), BR(0.03)], ov=[HL("UNGLAUBWÜRDIG", 1.6, scale=0.8, **HLC)], sfx=[], drift=(0.3, 0)),
 62: dict(fx=[L((0.7, 0.2), 0.06, 0.3, 36), BR(0.03)], ov=[CL(0.0, 2.0, dir=1, y0=2017, y1=2024, center=(1450, 470)), C("ein Dorf bei Turin · 2024")], sfx=[("footsteps-stone-01", 0.4, 0.2)], drift=(0, -0.3)),
 63: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 37), BR(0.03)], ov=[("bubble", 0.6, None, dict(lines=["Ich würde es wieder tun.", "Aber viel besser."], pos=(860, 60)))], sfx=[("glass-clink-01", 0.3, 0.15)], drift=(-0.3, 0)),
 64: dict(fx=[L((0.6, 0.12), 0.08, 0.35, 38), TL([(0.1, 0.5), (0.5, 0.6), (0.62, 0.55)], 1.2, 3.0)], ov=[C("Antwerpen · zwei Etagen unter der Erde")], sfx=[("footsteps-stone-01", 0.2, 0.2)], drift=(0.3, 0)),
 65: _M,
 66: dict(fx=[PU((0.5, 0.5), 0.12, 0.35, 1.2), BR(0.03, 4.0)], ov=[C("Abonnieren · Glocke aktivieren", a=1.0, size=64)], sfx=[("cinematic-boom-01", 9.0, 1.6)], drift=(0, -0.3)),
}
CHAPTERS = {9: ("KAPITEL 1", "DER MIETER", 2), 26: ("KAPITEL 2", "DAS WOCHENENDE", 3), 43: ("KAPITEL 3", "DAS SALAMIBROT", 4), 53: ("KAPITEL 4", "DIE VERSCHWUNDENE BEUTE", 5)}
PRE = {4: 0.5, 25: 0.5, 36: 0.5, 41: 0.6, 46: 0.6, 51: 0.5, 55: 0.5, 61: 0.4, 63: 0.6, 65: 0.5}
