"""Erzeugt bilddrehbuch.json aus lines.py + episode.py (Zahlen im Satz als Ziffern für die Prüfung)."""
import json, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "engine"))
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(H, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = load("lines").LINES; E = load("episode")
NUM = [("siebzehnter Februar zweitausenddrei","17. Februar 2003"),("fünfzehnter Februar zweitausenddrei","15. Februar 2003"),("einundzwanzigsten Februar","21. Februar"),
       ("November zweitausend","November 2000"),("zweitausendfünf","2005"),("Zweitausendneun","2009"),("zweitausenddreizehn","2013"),("Zweitausendsiebzehn","2017"),
       ("Zweitausendvierundzwanzig","2024"),("hundertdreiundzwanzig","123"),("hundertneun","109"),("hundert Millionen","100 Millionen"),("zwanzig Millionen","20 Millionen"),
       ("viereinhalb Millionen","4,5 Millionen"),("zehn Jahre","10 Jahre"),("fünf Jahre","5 Jahre"),("einundzwanzig","21"),("zehn Sicherheitsebenen","10 Sicherheitsebenen"),
       ("drei Tonnen","3 Tonnen"),("zwei Stockwerke","2 Stockwerke"),("hundert Fächer","100 Fächer")]
AN = {"lamp": "Flackernde Lampe", "smoke": "Regen, Schnee, Rauch", "snow": "Regen, Schnee, Rauch", "rain": "Regen, Schnee, Rauch", "breathe": "Panel-Fahrt", "pulse": "Flackernde Lampe", "flashes": "Blitzlicht",
      "flashlight": "Taschenlampe", "shatter": "Panel zerbricht"}
OV = {"caption": "Erzählkästchen", "headline": "Schlagzeile knallt", "wanted": "Fahndungsplakat", "clock": "Zeitsprung-Uhr", "bubble": "Sprechblase"}
MO = {"counter": "Beute-Zahl (`motion` counter)", "map": "Panel-Grafik Karte (`motion` map)", "flow": "Der Plan (`motion` flow)", "flip": "Fahndungsplakat dreht sich (`motion` flip)",
      "stack": "Akten-Stapel (`motion` stack)", "bars": "Zeitungsgrafik", "grid": "GESUCHT-Raster (`motion` grid)", "cipher": "Abgehörtes Telefonat"}
NEU = {5: "frage:wie", 6: "teaser:brot", 25: "frage:koenig", 28: "frage:eingang", 29: "antwort:eingang", 30: "antwort:wie", 41: "frage:taeter", 45: "teaser:rechnung", 46: "antwort:taeter", 52: "frage:koenig", 55: "frage:beute", 59: "frage:version", 61: "antwort:version", 65: "frage:beute"}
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
