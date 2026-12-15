"""Episode 008 – Charles Ponzi (Boston 1920). Panel-Effekte, Overlays, Geräusche, Kapitel, 2D-Motion-Clips.
Zeiten in Overlays/SFX sind Sekunden relativ zum Sprechbeginn des Panels.
MOTION (Pflicht, mind. 8): Zeilen ohne KI-Panel, der Clip zeigt die Grafik in einem Panel auf der Comicseite.
Schlagzeilen-Sound newspaper-slap-01 (von Laurin freigegeben 29.11.2026)."""
from engine import *

TITLE_AFTER = 8
TITLE_LINES = ["CHARLES PONZI", "GELD AUS DEM NICHTS"]
TWIST = 56
N_PANELS = 70
FIRST_CHAPTER_LABEL = "Der Ansturm"
EXTRA_LINE = "EXTRABLATT  ·  DER GRÖSSTE SCHWINDEL BOSTONS"
CH_PAUSE = 3.0
FLIP_GAP = 1.25
HEADLINE_SFX = "newspaper-slap-01"
DUCK = 0.62          # Musik unter Sprache >= 16 dB unter der Stimme (Laurin 24.11.2026)

BOS = [-71.06, 42.36]
MOTION = {
 6: ("counter", dict(label="ACHT MONATE · LAUT SUPREME COURT", value=9582000, prefix="$", items="money", caption="STARTKAPITAL: 150 DOLLAR")),
 10: ("map", dict(label="15. NOVEMBER 1903", view=[-30, 44, 900], pins=[dict(lonlat=[12.0, 44.4], label="ITALIEN"), dict(lonlat=BOS, label="BOSTON")], threads="chain")),
 13: ("map", dict(label="DER WEG NACH NORDEN", view=[-72.3, 44.0, 4200], pins=[dict(lonlat=BOS, label="BOSTON"), dict(lonlat=[-73.57, 45.50], label="MONTREAL")], threads="chain")),
 18: ("map", dict(label="1908 – 1912 · ZWEIMAL IN HAFT", view=[-77.5, 39.5, 2300], pins=[dict(lonlat=[-73.57, 45.50], label="MONTREAL"), dict(lonlat=[-84.39, 33.75], label="ATLANTA")], threads="chain")),
 22: ("flip", dict(teaser="Die Antwort der Bank ...", front=dict(icon="bank", title="HANOVER TRUST"), back=dict(title="ABGELEHNT", sub="Kredit über 2.000 Dollar"), at=1.4)),
 27: ("flow", dict(label="DIE IDEE · SO RECHNET PONZI", nodes=[dict(icon="money", label="Schein billig kaufen"), dict(icon="ship", label="nach Boston schicken"),
                                                             dict(icon="doc", label="gegen Briefmarken tauschen"), dict(icon="eye", label="Gewinn?")])),
 32: ("bars", dict(label="ZINSEN · 1920", title="WER ZAHLT MEHR?", unit=" %", bars=[["Bank (ein Jahr)", 5, False], ["Ponzi (45 Tage)", 50, True]])),
 34: ("flow", dict(label="DAS SYSTEM", nodes=[dict(icon="person", label="Neue Anleger zahlen ein"), dict(icon="money", label="Ponzi nimmt das Geld"),
                                             dict(icon="person", label="Alte Anleger bekommen Gewinn"), dict(icon="person", label="Noch mehr neue Anleger")])),
 37: ("counter", dict(label="ANFANG JULI 1920 · LAUT SUPREME COURT", value=1000000, prefix="$", suffix=" / WOCHE", items="money", caption="RUND EINE MILLION JEDE WOCHE")),
 42: ("counter", dict(label="BOSTON POST · 24. JULI 1920", value=8.5, dec=1, suffix=" MIO. $", items="none", caption="GESCHÄTZTES VERMÖGEN")),
 45: ("bars", dict(label="LAUT CLARENCE BARRON", title="DIE RECHNUNG GEHT NICHT AUF", unit="", bars=[["Nötige Scheine", 160000000, False], ["Im Umlauf", 27000, True]])),
 48: ("counter", dict(label="26. – 28. JULI 1920 · LAUT GERICHT", value=1500000, prefix="> $", items="money", caption="AUSGEZAHLT IN DREI TAGEN")),
 53: ("flip", dict(teaser="Fotos aus Montreal ...", front=dict(icon="person", title="FINANZGENIE?"), back=dict(title="C. PONZI", sub="verurteilter Fälscher"), at=1.6)),
 56: ("counter", dict(label="DIE PRÜFUNG · AUGUST 1920", value=61, prefix="$", items="none", caption="ANTWORTSCHEINE IM BESTAND")),
 58: ("bars", dict(label="DIE BILANZ · SCHÄTZUNG", title="WAS ZURÜCKKAM", unit=" CENT", bars=[["Eingezahlt", 100, False], ["Zurück (unter)", 30, True]])),
 61: ("map", dict(label="1925 – 1926 · DIE FLUCHT", view=[-80.5, 37.0, 2100], pins=[dict(lonlat=BOS, label="BOSTON"), dict(lonlat=[-81.66, 30.33], label="FLORIDA"), dict(lonlat=[-90.07, 29.95], label="NEW ORLEANS")], threads="chain")),
 63: ("map", dict(label="1934 – 1949", view="world", pins=[dict(lonlat=BOS, label="BOSTON"), dict(lonlat=[12.5, 41.9], label="ITALIEN"), dict(lonlat=[-43.2, -22.9], label="RIO")], threads="chain")),
 68: ("stack", dict(label="DREI DEUTUNGEN", cards=[["GENIE", "eine Idee, die Massen bewegt"], ["BETRÜGER", "Gewinne aus fremdem Geld"], ["DER ERSTE", "nur der Berühmteste"]], symbol="?", question="Was glaubst du?")),
}
_M = dict(fx=[], ov=[], sfx=[], drift=(0, 0))
HLC = dict(center=(W / 2, 880))

P = {
 1: dict(fx=[L((0.42, 0.2), 0.08, 0.3, 1), BR(0.03)], ov=[C("Boston · Juli 1920 · der Fall Charles Ponzi", size=56, big=True)], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.25)], drift=(0.3, 0)),
 2: dict(fx=[L((0.4, 0.1), 0.1, 0.35, 2), PU((0.5, 0.3), 0.1, 0.3, 1.5)], ov=[C("Charles Ponzi")], sfx=[("paper-fabric-crumple-36", 0.8, 0.2)], drift=(-0.3, 0)),
 3: dict(fx=[L((0.86, 0.08), 0.08, 0.35, 3), BR(0.03)], ov=[], sfx=[("empty-banknote-counter-01", 1.6, 0.14)], drift=(0, -0.3)),
 4: dict(fx=[PU((0.3, 0.4), 0.12, 0.3, 1.4), L((0.08, 0.25), 0.08, 0.3, 4)], ov=[HL("50 % IN 45 TAGEN", 1.6, scale=0.8, **HLC)], sfx=[], drift=(0.3, 0)),
 5: dict(fx=[TL([(0.1, 0.3), (0.45, 0.6), (0.5, 0.62)], 0.2, 2.8)], ov=[], sfx=[("lighter-flick-01", 0.1, 0.2)], drift=(-0.3, 0)),
 6: _M,
 7: dict(fx=[L((0.82, 0.3), 0.08, 0.35, 5), BR(0.03)], ov=[], sfx=[("footsteps-stone-01", 3.0, 0.2)], drift=(0, -0.3)),
 8: dict(fx=[L((0.35, 0.3), 0.06, 0.35, 6), SM((0.5, 0.85), 0.9, 0.25)], ov=[], sfx=[], drift=(0.3, 0)),
 # Kapitel 1 – Der Einwanderer
 9: dict(fx=[L((0.6, 0.2), 0.08, 0.3, 7), BR(0.03)], ov=[C("Italien")], sfx=[("footsteps-concrete-03", 0.4, 0.2)], drift=(-0.3, 0)),
 10: _M,
 11: dict(fx=[SM((0.7, 0.2), 0.9, 0.25), L((0.45, 0.55), 0.06, 0.3, 8)], ov=[("bubble", 2.0, None, dict(lines=["Zweieinhalb Dollar in bar.", "Und eine Million an Hoffnungen."], pos=(860, 60)))], sfx=[("coin-dropped-on-wooden-table-01", 0.8, 0.2)], drift=(0.3, 0)),
 12: dict(fx=[SM((0.2, 0.4), 0.7, 0.25), L((0.8, 0.2), 0.08, 0.3, 9)], ov=[], sfx=[("glass-clink-01", 0.4, 0.18)], drift=(0, -0.3)),
 13: _M,
 14: dict(fx=[SNOW(0.4), SH(-0.25)], ov=[C("Montreal · eine italienische Bank")], sfx=[("door-close-01", 1.8, 0.22)], drift=(-0.3, 0)),
 15: dict(fx=[TL([(0.9, 0.2), (0.55, 0.55), (0.5, 0.6)], 0.2, 2.6)], ov=[], sfx=[("scroll-unroll-01", 1.6, 0.12)], drift=(0.3, 0)),
 16: dict(fx=[L((0.7, 0.15), 0.08, 0.35, 10)], ov=[C("Kanada · 1908 bis 1910"), WA("CARLO PONZI", "VERURTEILT", "Kanada · 1908", (0.02, 0.12, 0.3, 0.62), 1.4, center=(1500, 560))], sfx=[("iron-gate-01", 0.3, 0.22), ("keys-jingling-01", 2.6, 0.18)], drift=(0, -0.3)),
 17: dict(fx=[SNOW(0.35), L((0.5, 0.5), 0.08, 0.35, 11)], ov=[C("an der Grenze zu den USA")], sfx=[("footsteps-concrete-03", 0.3, 0.2)], drift=(-0.3, 0)),
 18: _M,
 19: dict(fx=[L((0.55, 0.3), 0.08, 0.3, 12), BR(0.03)], ov=[CL(0.0, 2.4, dir=1, y0=1912, y1=1917, center=(1450, 470)), C("Boston · 1917")], sfx=[("door-close-01", 2.8, 0.18)], drift=(0.3, 0)),
 20: dict(fx=[L((0.3, 0.2), 0.08, 0.35, 13), PU((0.5, 0.5), 0.1, 0.25, 1.5)], ov=[C("Februar 1918")], sfx=[("glass-clink-01", 1.2, 0.15)], drift=(0, -0.3)),
 21: dict(fx=[L((0.5, 0.12), 0.08, 0.3, 14), BR(0.03)], ov=[C("Hanover Trust · 2.000 Dollar Kredit?")], sfx=[("footsteps-stone-01", 0.3, 0.2)], drift=(-0.3, 0)),
 22: _M,
 # Kapitel 2 – Der Gutschein
 23: dict(fx=[L((0.75, 0.3), 0.08, 0.3, 15), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=1918, y1=1919, center=(1450, 470)), C("August 1919 · ein Brief aus Spanien")], sfx=[("paper-fabric-crumple-36", 1.6, 0.22)], drift=(0.3, 0)),
 24: dict(fx=[TL([(0.1, 0.2), (0.5, 0.45), (0.52, 0.48)], 0.2, 2.6), PU((0.5, 0.45), 0.1, 0.3, 1.4)], ov=[C("ein internationaler Antwortschein")], sfx=[("scroll-unroll-01", 2.6, 0.2)], drift=(0, -0.3)),
 25: dict(fx=[PU((0.5, 0.5), 0.12, 0.3, 1.5), BR(0.03)], ov=[C("seit 1906 · Porto für die Antwort")], sfx=[("paper-fabric-card-flip-06", 1.0, 0.18)], drift=(-0.3, 0)),
 26: dict(fx=[L((0.25, 0.2), 0.08, 0.3, 16), L((0.75, 0.2), 0.08, 0.3, 17)], ov=[C("30 Centavos  →  Briefmarke für 5 Cent")], sfx=[("coin-dropped-on-wooden-table-01", 0.6, 0.2)], drift=(0.3, 0)),
 27: _M,
 28: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 18), BR(0.03)], ov=[], sfx=[("paper-fabric-card-flip-06", 1.8, 0.18)], drift=(0, -0.3)),
 29: dict(fx=[L((0.6, 0.15), 0.08, 0.3, 19), PU((0.3, 0.4), 0.1, 0.25, 1.4)], ov=[], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.15)], drift=(-0.3, 0)),
 30: dict(fx=[L((0.5, 0.1), 0.1, 0.35, 20), BR(0.03)], ov=[C("Dezember 1919 · Securities Exchange Company")], sfx=[("door-lock-01", 2.0, 0.2)], drift=(0.3, 0)),
 31: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 21), PU((0.5, 0.6), 0.1, 0.3, 1.4)], ov=[], sfx=[("coin-dropped-on-wooden-table-01", 1.0, 0.18)], drift=(0, -0.3)),
 32: _M,
 33: dict(fx=[L((0.4, 0.2), 0.08, 0.3, 22), BR(0.03)], ov=[C("pünktlich · mit Gewinn")], sfx=[("empty-banknote-counter-01", 0.5, 0.18)], drift=(-0.3, 0)),
 34: _M,
 35: dict(fx=[L((0.3, 0.2), 0.08, 0.3, 23), L((0.7, 0.6), 0.08, 0.3, 24)], ov=[C("10 % Provision für Vertreter")], sfx=[], drift=(0.3, 0)),
 36: dict(fx=[L((0.6, 0.3), 0.08, 0.3, 25), BR(0.03)], ov=[C("Niles Building · School Street 27")], sfx=[("footsteps-concrete-03", 0.2, 0.22)], drift=(0, -0.3)),
 37: _M,
 38: dict(fx=[L((0.4, 0.3), 0.08, 0.35, 26), PU((0.7, 0.75), 0.08, 0.3, 1.6)], ov=[C("Lexington · zwölf Zimmer")], sfx=[("car-door-opening-and-closing-01", 1.2, 0.2)], drift=(-0.3, 0)),
 39: dict(fx=[SM((0.45, 0.35), 0.7, 0.3), L((0.5, 0.1), 0.08, 0.3, 27)], ov=[HL("PONZI KAUFT DIE BANK", 2.4, scale=0.8, **HLC)], sfx=[("match-strike-01", 0.3, 0.2)], drift=(0.3, 0)),
 40: dict(fx=[SM((0.5, 0.2), 0.8, 0.25), L((0.3, 0.15), 0.08, 0.3, 28)], ov=[], sfx=[("paper-fabric-card-flip-06", 2.2, 0.18)], drift=(0, -0.3)),
 # Kapitel 3 – Die Rechnung
 41: dict(fx=[L((0.5, 0.1), 0.1, 0.35, 29), BR(0.03)], ov=[C("Boston Post · 24. Juli 1920")], sfx=[("machine_engine", 0.0, 0.12)], drift=(-0.3, 0)),
 42: _M,
 43: dict(fx=[L((0.4, 0.12), 0.08, 0.35, 30), PU((0.5, 0.6), 0.1, 0.25, 1.5)], ov=[C("Clarence Barron · Finanzjournalist")], sfx=[("paper-fabric-card-flip-06", 1.4, 0.18)], drift=(0.3, 0)),
 44: dict(fx=[TL([(0.5, 0.95), (0.5, 0.4), (0.5, 0.1)], 0.2, 3.0)], ov=[C("160.000.000 Scheine nötig")], sfx=[], drift=(0, -0.3)),
 45: _M,
 46: dict(fx=[L((0.5, 0.15), 0.08, 0.3, 31), BR(0.03)], ov=[C("26. Juli 1920 · Prüfung der Bücher")], sfx=[("door-close-01", 0.3, 0.2)], drift=(-0.3, 0)),
 47: dict(fx=[L((0.7, 0.2), 0.08, 0.3, 32), PU((0.5, 0.6), 0.12, 0.3, 1.2)], ov=[C("27. Juli · School Street"), HL("ANSTURM AUF PONZI", 1.4, scale=0.8, **HLC)], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.3)], drift=(0.3, 0)),
 48: _M,
 49: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 33), BR(0.03)], ov=[C("2. August 1920 · William McMasters")], sfx=[("paper-fabric-card-flip-06", 2.0, 0.18)], drift=(0, -0.3)),
 50: dict(fx=[L((0.4, 0.2), 0.08, 0.3, 34)], ov=[HL("HOFFNUNGSLOS PLEITE", 1.2, scale=0.8, **HLC)], sfx=[("paper-fabric-crumple-36", 0.3, 0.2)], drift=(-0.3, 0)),
 51: dict(fx=[SH(-0.25), L((0.5, 0.1), 0.08, 0.3, 35)], ov=[C("9. August · Zahlungen gestoppt")], sfx=[("door-lock-01", 1.8, 0.22)], drift=(0.3, 0)),
 52: dict(fx=[TL([(0.1, 0.8), (0.45, 0.45), (0.5, 0.42)], 0.4, 2.6), FL([(3.0, (0.5, 0.4))])], ov=[C("11. August 1920")], sfx=[("office-camera-08", 3.0, 0.22)], drift=(0, -0.3)),
 53: _M,
 54: dict(fx=[FL([(0.5, (0.3, 0.4)), (1.2, (0.7, 0.4)), (2.4, (0.5, 0.4))])], ov=[C("12. August 1920"), HL("PONZI IN HAFT", 2.6, scale=0.85, **HLC)], sfx=[("office-camera-08", 0.5, 0.25), ("footsteps-stone-01", 1.4, 0.18)], drift=(-0.3, 0)),
 # Kapitel 4 – Das Erbe
 55: dict(fx=[TL([(0.9, 0.2), (0.5, 0.55), (0.45, 0.6)], 0.2, 2.8), L((0.5, 0.1), 0.08, 0.3, 36)], ov=[C("Prüfer Edwin Pride")], sfx=[("paper-fabric-card-flip-06", 1.0, 0.18)], drift=(0.3, 0)),
 56: _M,
 57: dict(fx=[L((0.5, 0.2), 0.08, 0.3, 37), BR(0.03)], ov=[C("rund 40.000 Anleger · Schätzung")], sfx=[("daily-20260923-hushed-crowd-walla-short", 0.0, 0.18)], drift=(0, -0.3)),
 58: _M,
 59: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 38), BR(0.03)], ov=[C("November 1920 · Bundesgericht"), HL("FÜNF JAHRE HAFT", 3.4, scale=0.8, **HLC)], sfx=[("hammer-01", 3.2, 0.22)], drift=(-0.3, 0)),
 60: dict(fx=[L((0.2, 0.2), 0.08, 0.3, 39), L((0.8, 0.2), 0.08, 0.3, 40)], ov=[C("Massachusetts · 1922 bis 1925")], sfx=[("iron-gate-01", 3.4, 0.2)], drift=(0.3, 0)),
 61: _M,
 62: dict(fx=[SM((0.3, 0.2), 0.9, 0.3), L((0.6, 0.4), 0.08, 0.3, 41)], ov=[CL(0.0, 2.2, dir=1, y0=1925, y1=1934, center=(1450, 470)), C("Boston · 7. Oktober 1934")], sfx=[("footsteps-stone-01", 2.4, 0.18)], drift=(0, -0.3)),
 63: _M,
 64: dict(fx=[L((0.55, 0.3), 0.06, 0.3, 42), BR(0.03)], ov=[CL(0.0, 2.2, dir=1, y0=1934, y1=1949, center=(1450, 470)), C("Rio de Janeiro · Januar 1949")], sfx=[], drift=(-0.3, 0)),
 65: dict(fx=[L((0.5, 0.1), 0.08, 0.35, 43), PU((0.5, 0.5), 0.1, 0.3, 1.4)], ov=[HL("PULITZERPREIS 1921", 0.8, scale=0.8, **HLC)], sfx=[("machine_engine", 0.0, 0.1)], drift=(0.3, 0)),
 66: dict(fx=[PU((0.5, 0.85), 0.14, 0.35, 1.3), L((0.5, 0.15), 0.08, 0.3, 44)], ov=[C("das Ponzi-System")], sfx=[("impact-crate-break-08", 2.8, 0.15)], drift=(0, -0.3)),
 67: dict(fx=[FL([(1.0, (0.3, 0.4)), (1.8, (0.6, 0.4)), (2.6, (0.4, 0.4))]), SNOW(0.3)], ov=[CL(0.0, 2.2, dir=1, y0=1920, y1=2008, center=(1450, 470)), C("New York · Dezember 2008")], sfx=[("office-camera-08", 1.0, 0.2)], drift=(-0.3, 0)),
 68: _M,
 69: dict(fx=[L((0.5, 0.15), 0.08, 0.35, 45), TL([(0.1, 0.5), (0.5, 0.55), (0.55, 0.55)], 0.8, 3.0)], ov=[C("Schreib es in die Kommentare")], sfx=[("lighter-flick-01", 0.6, 0.18)], drift=(0.3, 0)),
 70: dict(fx=[L((0.6, 0.3), 0.08, 0.35, 46), BR(0.03, 4.0)], ov=[C("Abonnieren · Glocke aktivieren", a=1.0, size=64)], sfx=[("cinematic-boom-01", 9.0, 1.6)], drift=(0, -0.3)),
}
CHAPTERS = {9: ("KAPITEL 1", "DER EINWANDERER", 2), 23: ("KAPITEL 2", "DER GUTSCHEIN", 3), 41: ("KAPITEL 3", "DIE RECHNUNG", 4), 55: ("KAPITEL 4", "DAS ERBE", 5)}
PRE = {4: 0.4, 22: 0.5, 34: 0.5, 45: 0.6, 50: 0.5, 53: 0.7, 56: 0.7, 59: 0.4, 64: 0.5, 68: 0.5}
