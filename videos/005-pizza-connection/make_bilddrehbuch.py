"""Erzeugt bilddrehbuch.json aus lines.py + episode.py (Zahlen im Satz als Ziffern für die Prüfung)."""
import json, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "engine"))
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(H, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
L = load("lines").LINES; E = load("episode")
NUM = [("neunzehnhundertdreiundsechzig","1963"),("neunzehnhundertachtundsiebzig","1978"),("neunzehnhundertneunundsiebzig","1979"),("neunzehnhundertfünfundsiebzig","1975"),
       ("neunzehnhundertvierundachtzig","1984"),("neunzehnhundertachtzig","1980"),("neunzehnhundertfünfundachtzig","1985"),("neunzehnhundertsechsundachtzig","1986"),
       ("neunzehnhundertsiebenundachtzig","1987"),("Neunzehnhundertzweiundneunzig","1992"),("zweitausendvier","2004"),("dreitausendachthundert","3800"),
       ("mehr als anderthalb Milliarden","mehr als 1,5 Milliarden"),("eins Komma sechs Milliarden","1,6 Milliarden"),("eine Tonne","1 Tonne"),("sechzig Millionen","60 Millionen"),
       ("siebzehneinhalb Millionen","17,5 Millionen"),("achtzehnhundert Kilogramm","1800 Kilogramm"),("dreiundneunzig","93"),("zehn Ländern","10 Ländern"),("Sieben Außenstellen","7 Außenstellen"),
       ("siebten April","7. April"),("neunten April","9. April"),("Fast dreißig","Fast 30"),("zweiundzwanzig","22"),("dreihundert Zeugen","300 Zeugen"),("zweiten März","2. März"),
       ("fünfundvierzig Jahre","45 Jahre"),("vierhundertvierundsiebzig","474"),("achtzig Jahren","80 Jahren")]
AN = {"lamp": "Flackernde Lampe", "smoke": "Regen, Schnee, Rauch", "snow": "Regen, Schnee, Rauch", "rain": "Regen, Schnee, Rauch", "breathe": "Panel-Fahrt", "pulse": "Flackernde Lampe", "flashes": "Blitzlicht",
      "flashlight": "Taschenlampe", "shatter": "Panel zerbricht"}
OV = {"caption": "Erzählkästchen", "headline": "Schlagzeile knallt", "wanted": "Fahndungsplakat", "clock": "Zeitsprung-Uhr", "bubble": "Sprechblase"}
MO = {"counter": "Beute-Zahl (`motion` counter)", "map": "Panel-Grafik Karte (`motion` map)", "flow": "Der Plan (`motion` flow)", "flip": "Fahndungsplakat dreht sich (`motion` flip)",
      "stack": "Akten-Stapel (`motion` stack)", "bars": "Zeitungsgrafik", "grid": "GESUCHT-Raster (`motion` grid)", "cipher": "Abgehörtes Telefonat"}
NEU = {2: "frage:fbi", 7: "frage:wie", 13: "frage:amerika", 16: "antwort:fbi", 22: "antwort:amerika", 20: "frage:menge", 24: "antwort:menge", 21: "antwort:wie", 23: "frage:geld", 31: "antwort:geld", 30: "frage:akte", 36: "frage:hoeren", 37: "frage:code", 40: "antwort:code", 41: "antwort:hoeren", 44: "frage:falle", 48: "antwort:falle", 49: "frage:beweis", 62: "antwort:akte", 61: "antwort:beweis", 60: "frage:urteil", 62: "antwort:akte", 64: "frage:italien", 66: "antwort:italien", 63: "antwort:urteil", 69: "teaser:tarnung"}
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
