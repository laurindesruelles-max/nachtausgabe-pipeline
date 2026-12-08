"""Erzeugt bilddrehbuch.json aus lines.py + episode.py (Zahlen im Satz als Ziffern für die Prüfung)."""
import json, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "engine"))
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(H, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = load("lines").LINES; E = load("episode")
NUM = [("neunzehnhundertachtundvierzig","1948"),("neunzehnhundertfünfundsechzig","1965"),("neunzehnhundertachtundsechzig","1968"),("neunzehnhundertneunundsechzig","1969"),
       ("neunzehnhundertsiebzig","1970"),("neunzehnhundertvierundsiebzig","1974"),("neunzehnhundertfünfundsiebzig","1975"),("Neunzehnhundertachtundsiebzig","1978"),
       ("Neunzehnhundertachtzig","1980"),("Zweitausendzweiundzwanzig","2022"),("Zweitausendzwei","2002"),("zweitausendzwanzig","2020"),("sechzehn","16"),("Zweieinhalb Millionen","2,5 Millionen"),
       ("zweieinhalb Millionen","2,5 Millionen"),("sechsundzwanzig","26"),("dreitausendvierhundert","3400"),("zwei fünf drei sechs sieben","25367"),("zwölfhundert","1200"),
       ("vierzehnten Februar","14. Februar"),("zwölf Jahre","12 Jahre"),("drei Monate","3 Monate"),("zwei Monate","2 Monate"),("acht Jahre","8 Jahre"),("Zehn Stück","10 Stück"),
       ("fünf Bundesstaaten","5 Bundesstaaten"),("fünfzehnhundert","1500"),("Vier Tage","4 Tage"),("zehn Jahre","10 Jahre"),("zwei Jahre","2 Jahre"),("zwei Jahren","2 Jahren"),
       ("zweihundertfünfzigtausend","250000"),("zwanzig- bis dreißigtausend","20000 bis 30000"),("drei Jahre","3 Jahre")]
AN = {"lamp": "Flackernde Lampe", "smoke": "Regen, Schnee, Rauch", "snow": "Regen, Schnee, Rauch", "rain": "Regen, Schnee, Rauch", "breathe": "Panel-Fahrt", "pulse": "Flackernde Lampe", "flashes": "Blitzlicht",
      "flashlight": "Taschenlampe", "shatter": "Panel zerbricht"}
OV = {"caption": "Erzählkästchen", "headline": "Schlagzeile knallt", "wanted": "Fahndungsplakat", "clock": "Zeitsprung-Uhr", "bubble": "Sprechblase"}
MO = {"counter": "Beute-Zahl (`motion` counter)", "map": "Panel-Grafik Karte (`motion` map)", "flow": "Der Plan (`motion` flow)", "flip": "Fahndungsplakat dreht sich (`motion` flip)",
      "stack": "Akten-Stapel (`motion` stack)", "bars": "Zeitungsgrafik", "grid": "GESUCHT-Raster (`motion` grid)", "cipher": "Abgehörtes Telefonat"}
NEU = {5: "frage:wo", 6: "frage:widerspruch", 24: "frage:beleg", 28: "antwort:wo", 30: "antwort:beleg", 32: "frage:freiheit", 38: "antwort:freiheit", 40: "frage:europa", 44: "antwort:europa", 43: "frage:panam", 47: "antwort:panam", 54: "frage:legende", 57: "antwort:widerspruch", 60: "antwort:legende", 60: "frage:reaktion", 64: "antwort:reaktion", 65: "frage:deutung", 66: "teaser:deutung"}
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
