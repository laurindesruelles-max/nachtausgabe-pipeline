"""Erzeugt bilddrehbuch.json aus lines.py + episode.py (Zahlen im Satz als Ziffern für die Prüfung)."""
import json, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "engine"))
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(H, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = load("lines").LINES; E = load("episode")
NUM = [("neunzehnhunderteinundsiebzig", "1971"), ("neunzehnhundertsechsundsiebzig", "1976"), ("neunzehnhundertachtzig", "1980"), ("Zweitausendeins", "2001"), ("zweitausendsechzehn", "2016"),
       ("vierundzwanzigste", "24."), ("zehnten", "10."), ("vierzehn Uhr fünfzig", "14:50 Uhr"), ("siebzehn Uhr sechsundvierzig", "17:46 Uhr"), ("neunzehn Uhr vierzig", "19:40 Uhr"),
       ("acht Uhr abends", "20 Uhr"), ("zwanzig Uhr dreizehn", "20:13 Uhr"), ("dreiundzwanzig Uhr zwei", "23:02 Uhr"), ("zweihunderttausend Dollar", "200000 Dollar"),
       ("dreitausend Meter", "3000 Meter"), ("Fünfundvierzig Jahre", "45 Jahre"), ("fünfundvierzig Jahren", "45 Jahren"), ("dreihundertfünf", "305"), ("siebenhundertsiebenundzwanzig", "727"),
       ("achtzehn E", "18 E"), ("dreißig Minuten", "30 Minuten"), ("Zehntausend Scheine", "10000 Scheine"), ("neun Kilogramm", "9 Kilogramm"), ("sechsunddreißig", "36"),
       ("fünfzehn Grad", "15 Grad"), ("fünftausendachthundert Dollar", "5800 Dollar"), ("hundertneunzigtausend Dollar", "190000 Dollar"), ("achthundert", "800"),
       ("fünfhunderttausend Dollar", "500000 Dollar"), ("achtjährige", "8-jährige"), ("acht Zigarettenstummel", "8 Zigarettenstummel"), ("acht rote", "8 rote"), ("zwei Stunden", "2 Stunden")]
AN = {"lamp": "Flackernde Lampe", "smoke": "Regen, Schnee, Rauch", "snow": "Regen, Schnee, Rauch", "rain": "Regen, Schnee, Rauch", "breathe": "Panel-Fahrt", "pulse": "Flackernde Lampe", "flashes": "Blitzlicht",
      "flashlight": "Taschenlampe", "shatter": "Panel zerbricht"}
OV = {"caption": "Erzählkästchen", "headline": "Schlagzeile knallt", "wanted": "Fahndungsplakat", "clock": "Zeitsprung-Uhr", "bubble": "Sprechblase"}
MO = {"counter": "Beute-Zahl (`motion` counter)", "map": "Panel-Grafik Karte (`motion` map)", "flow": "Der Plan (`motion` flow)", "flip": "Fahndungsplakat dreht sich (`motion` flip)",
      "stack": "Akten-Stapel (`motion` stack)", "bars": "Zeitungsgrafik", "grid": "GESUCHT-Raster (`motion` grid)"}
NEU = {3: "frage:wer", 6: "frage:ueberlebt", 23: "frage:vier", 31: "antwort:vier", 36: "frage:wissen", 41: "frage:sprung", 44: "antwort:sprung", 46: "antwort:wissen", 48: "frage:wo", 53: "frage:geld", 56: "antwort:geld", 57: "frage:fundort", 58: "antwort:wo", 60: "frage:mccoy", 66: "antwort:mccoy", 67: "antwort:wer", 68: "antwort:ueberlebt", 69: "teaser:deutung"}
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
