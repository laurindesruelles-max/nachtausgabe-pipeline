"""Erzeugt bilddrehbuch.json aus lines.py + episode.py (Zahlen im Satz als Ziffern für die Prüfung)."""
import json, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "engine"))
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(H, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = load("lines").LINES; E = load("episode")
NUM = [("fünfzehnten November neunzehnhundertdrei","15. November 1903"),("vierundzwanzigsten Juli neunzehnhundertzwanzig","24. Juli 1920"),("sechsundzwanzigsten Juli","26. Juli"),
       ("zweiten August","2. August"),("neunten August","9. August"),("zwölften August","12. August"),("siebten Oktober","7. Oktober"),
       ("Juli neunzehnhundertzwanzig","Juli 1920"),("November neunzehnhundertzwanzig","November 1920"),("neunzehnhundertacht","1908"),("neunzehnhundertzehn","1910"),
       ("Neunzehnhundertsiebzehn","1917"),("Februar neunzehnhundertachtzehn","Februar 1918"),("August neunzehnhundertneunzehn","August 1919"),
       ("Dezember neunzehnhundertneunzehn","Dezember 1919"),("Neunzehnhundertvierunddreißig","1934"),("Januar neunzehnhundertneunundvierzig","Januar 1949"),
       ("hundertsechzig Millionen","160 Millionen"),("siebenundzwanzigtausend","27000"),("vierzigtausend","40000"),("hundertfünfzig Dollar","150 Dollar"),
       ("zehn Millionen","10 Millionen"),("achteinhalb Millionen","8,5 Millionen"),("anderthalb Millionen","1,5 Millionen"),("eine Million Dollar","1 Million Dollar"),
       ("drei Millionen","3 Millionen"),("einundsechzig Dollar","61 Dollar"),("fünfundsiebzig Dollar","75 Dollar"),("zweitausend Dollar","2000 Dollar"),
       ("zweieinhalb Dollar","2,5 Dollar"),("dreißig Centavos","30 Centavos"),("fünf Cent","5 Cent"),("dreißig Cent","30 Cent"),("Fünfzig Prozent","50 Prozent"),
       ("fünfzig Prozent","50 Prozent"),("fünfundvierzig Tagen","45 Tagen"),("fünf Prozent","5 Prozent"),("zehn Prozent","10 Prozent"),("fünf Jahre","5 Jahre"),
       ("fünf Italiener","5 Italiener"),("zwölf Zimmern","12 Zimmern"),("acht Monaten","8 Monaten"),("drei Tagen","3 Tagen"),("neunzig Jahre","90 Jahre"),
       ("School Street siebenundzwanzig","School Street 27")]
AN = {"lamp": "Flackernde Lampe", "smoke": "Regen, Schnee, Rauch", "snow": "Regen, Schnee, Rauch", "rain": "Regen, Schnee, Rauch", "breathe": "Panel-Fahrt", "pulse": "Flackernde Lampe", "flashes": "Blitzlicht",
      "flashlight": "Taschenlampe", "shatter": "Panel zerbricht"}
OV = {"caption": "Erzählkästchen", "headline": "Schlagzeile knallt", "wanted": "Fahndungsplakat", "clock": "Zeitsprung-Uhr", "bubble": "Sprechblase"}
MO = {"counter": "Beute-Zahl (`motion` counter)", "map": "Panel-Grafik Karte (`motion` map)", "flow": "Der Plan (`motion` flow)", "flip": "Fahndungsplakat dreht sich (`motion` flip)",
      "stack": "Akten-Stapel (`motion` stack)", "bars": "Zeitungsgrafik", "grid": "GESUCHT-Raster (`motion` grid)", "cipher": "Abgehörtes Telefonat"}
NEU = {2: "frage:geld", 5: "teaser:gutschein", 6: "frage:wie", 18: "teaser:foto", 22: "frage:bank", 28: "frage:trick", 34: "antwort:trick", 39: "antwort:bank", 40: "frage:rechnung", 45: "antwort:rechnung", 53: "antwort:foto", 56: "antwort:wie", 68: "frage:deutung"}
out = []
for k in sorted(L):
    s = L[k]
    for a, b in NUM: s = s.replace(a, b)
    p = E.P[k]; evs = []
    if k in E.CHAPTERS: evs.append(("Extrablatt", "Extrablatt aus der Druckerpresse: " + E.CHAPTERS[k][1]))
    if k in E.MOTION: evs.append((MO[E.MOTION[k][0]], f"2D-Grafik im Panel: {E.MOTION[k][1].get('label', '')} {E.MOTION[k][1].get('caption', '')}".strip()))
    for o in p["ov"]: evs.append((OV.get(o[0], "Erzählkästchen"), f"{OV.get(o[0])}: {o[3].get('text') or o[3].get('name') or o[3].get('lines') or o[3].get('y1', '')}"))
    for f in p["fx"]: evs.append((AN[f["type"]], f"{AN[f['type']]} im Panel (Szene: Zeile {k})"))
    evs.append(("Panel-Fahrt", "Kamera fährt im Panel weiter, dann Sprung zum nächsten Panel"))
    seen, ev2 = set(), []
    for a, z in evs:
        if a not in seen: seen.add(a); ev2.append((a, z))
    dur = len(L[k].split()) / 2.4 + 1.0 + (E.CH_PAUSE if k in E.CHAPTERS else 0)
    n = int(dur // 4.2) + 1
    pad = [("Panel-Fahrt", "Kamera driftet weiter durchs Panel"), ("Flackernde Lampe", "Licht im Panel flackert")]
    while len(ev2) < n: ev2.append(pad[len(ev2) % 2])
    n = min(n, len(ev2)) if dur > 4.2 * len(ev2) else n
    ev2 = ev2[:max(1, n)]; n = len(ev2)
    has_t = any(c.isdigit() for c in s)
    import re
    inh = ["geschehen"] + (["zeit"] if __import__("bilddrehbuch").UHR.search(s) or __import__("bilddrehbuch").JAHR.search(s) or re.search(r"\b\d{1,2}[:.]\d{2}\s*(Uhr)?\b|\b\d{1,2}\s*Uhr\b|\b(1[0-9]{3}|20[0-9]{2})\b", s) else []) + (["zahl"] if has_t else [])
    for i, (a, z) in enumerate(ev2):
        out.append({"satz": s if i == 0 else "", "sek": round(dur / n, 1), "zeigt": z + f" – Zeile {k}: {L[k][:60]}", "animation": a, "inhalt": inh,
                    "genauigkeit": "exakt" if (has_t or k in E.MOTION or i == 0) else "schema", "neugier": NEU.get(k, "") if i == 0 else "",
                    "kapitel": max([0] + [c for c in E.CHAPTERS if c <= k])})
json.dump(out, open(os.path.join(H, "bilddrehbuch.json"), "w"), ensure_ascii=False, indent=1)
print(len(out), "Einträge")
