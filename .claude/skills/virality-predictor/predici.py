#!/usr/bin/env python3
"""Virality predictor per i Reel di @raisscustom.

Dà un punteggio 0-100 a un Reel PRIMA di pubblicarlo e stima le views,
confrontandolo con lo storico vero (storico.json, numeri Windsor).

Uso:
  python3 predici.py --gancio "Pneu 225 ou 245 : quelle différence ?" \
                     --domanda "225 ou 245 ?" [--video reel.mp4] [--durata 28]
  python3 predici.py --storico      # mostra come il modello valuta i Reel già usciti
"""
import argparse, json, math, os, re, subprocess, statistics

HERE = os.path.dirname(os.path.abspath(__file__))

# Temi che riguardano quasi ogni automobilista -> più pubblico (lezione dei cerchi)
UNIVERSALI = ["jante", "pneu", "pouce", "vitre", "teint", "couleur", "noir", "blanc", "gris", "toit", "lavage",
              "brosse", "rayure", "phare", "led", "cuir", "siège", "volant", "parfum", "clim"]
MEDI = ["échappement", "echappement", "son", "bruit", "wrap", "ppf", "aileron", "spoiler", "diffuseur", "carbone",
        "custom", "série", "inox", "titane", "rabaiss", "suspension", "frein", "body kit"]
NICCHIA = ["turbo", "intercooler", "dump", "stage", "reprog", "valve", "fap", "injection", "calculateur", "pops"]
SCELTE_PERSONALI = ["noir", "gris", "blanc", "rouge", "bleu", "mat", "brillant", "cuir", "alcantara", "origine"]


def opzioni(domanda):
    d = domanda.lower().strip(" ?؟!")
    d = re.sub(r"^(et toi\s*:?\s*)", "", d)
    parti = [p.strip() for p in re.split(r",| ou | ولا |\bor\b", d) if p.strip()]
    return parti


def tema_punti(testo):
    t = testo.lower()
    if any(k in t for k in UNIVERSALI):
        return 20, "universale"
    if any(k in t for k in MEDI):
        return 12, "medio"
    if any(k in t for k in NICCHIA):
        return 5, "di nicchia"
    return 10, "non riconosciuto"


def punteggio(gancio, domanda, durata=None, astuce=True, frame0_ok=True):
    det = {}
    ops = opzioni(domanda)
    n = len(ops)
    # 1) domanda finale (max 40): la leva dei commenti
    if n == 2:
        q = 18; det["domanda"] = "scelta tra 2 (+18)"
    elif n >= 3:
        q = 4; det["domanda"] = f"{n} opzioni: troppe (+4)"
    else:
        q = 6; det["domanda"] = "domanda aperta (+6)"
    if any(re.search(r"\d", o) for o in ops):
        q += 14; det["domanda"] += ", con numeri: ognuno dice il suo (+14)"
    elif any(any(w in o for w in SCELTE_PERSONALI) for o in ops):
        q += 8; det["domanda"] += ", scelta di gusto personale (+8)"
    else:
        det["domanda"] += ", opinione/teoria: pochi commenti (+0)"
    q = min(q, 40)
    # 2) tema (max 20)
    t, tlab = tema_punti(gancio + " " + domanda)
    det["tema"] = f"{tlab} (+{t})"
    # 3) gancio (max 20)
    g = 0; gl = []
    if re.search(r"\d", gancio): g += 6; gl.append("numero (+6)")
    if "?" in gancio or "؟" in gancio: g += 6; gl.append("domanda (+6)")
    if frame0_ok: g += 8; gl.append("auto e testo al secondo 0 (+8)")
    det["gancio"] = ", ".join(gl) or "debole (+0)"
    # 4) durata (max 12)
    if durata is None:
        dpt = 8; det["durata"] = "sconosciuta (+8)"
    elif durata <= 20:
        dpt = 12; det["durata"] = f"{durata:.0f} s (+12)"
    elif durata <= 26:
        dpt = 10; det["durata"] = f"{durata:.0f} s (+10)"
    elif durata <= 30:
        dpt = 7; det["durata"] = f"{durata:.0f} s (+7)"
    else:
        dpt = 3; det["durata"] = f"{durata:.0f} s: lungo, la gente guarda ~10 s (+3)"
    # 5) da salvare (max 8)
    s = 8 if astuce else 2
    det["salvataggi"] = "astuce da salvare (+8)" if astuce else "niente astuce (+2)"
    tot = q + t + g + dpt + s
    return tot, det


def controlla_video(path):
    """Controlli automatici sul file: durata, voce al secondo 0, fotogrammi neri, primo fotogramma non vuoto."""
    out = {}
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode())
    out["durata"] = d
    log = subprocess.run(["ffmpeg", "-hide_banner", "-t", "3", "-i", path, "-af", "silencedetect=n=-35dB:d=0.4", "-vn", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"silence_end: ([\d.]+)", log)
    first_silence_start = re.search(r"silence_start: ([\d.]+)", log)
    out["voce_subito"] = not (first_silence_start and float(first_silence_start.group(1)) < 0.1 and m and float(m.group(1)) > 0.8)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vf", "blackdetect=d=0.1:pix_th=0.05", "-an", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    out["fotogrammi_neri"] = len(re.findall("black_start", log))
    y = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-frames:v", "1", "-vf", "scale=64:114,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True).stdout
    out["frame0_ok"] = (sum(y) / max(1, len(y))) > 12
    return out


def carica_storico():
    st = json.load(open(os.path.join(HERE, "storico.json")))
    return [r for r in st if "account appena nato" not in r.get("nota", "")]


def calibra(st):
    xs, ys = [], []
    base = statistics.median(r["views"] for r in st)
    for r in st:
        sc, _ = punteggio(r["titolo"], r["domanda"], r.get("durata"))
        xs.append(sc); ys.append(math.log(r["views"] / base))
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx if sxx else 0; a = my - b * mx
    syy = sum((y - my) ** 2 for y in ys)
    r = sxy / math.sqrt(sxx * syy) if sxx and syy else 0
    return base, a, b, r, xs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gancio", default="")
    ap.add_argument("--domanda", default="")
    ap.add_argument("--video")
    ap.add_argument("--durata", type=float)
    ap.add_argument("--no-astuce", action="store_true")
    ap.add_argument("--storico", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    st = carica_storico()
    base, ca, cb, r, xs = calibra(st)
    if a.storico:
        print(f"Base (mediana views): {base:.0f} · correlazione punteggio/views: r = {r:.2f} su {len(st)} Reel\n")
        for row, sc in sorted(zip(st, xs), key=lambda z: -z[1]):
            print(f"{sc:3.0f}/100  stima {base*math.exp(ca+cb*sc):5.0f}  vere {row['views']:5d}  {row['titolo']}")
        return
    chk = controlla_video(a.video) if a.video else {}
    dur = a.durata or chk.get("durata")
    sc, det = punteggio(a.gancio, a.domanda, dur, not a.no_astuce, chk.get("frame0_ok", True))
    stima = base * math.exp(ca + cb * sc)
    vicini = sorted(zip(st, xs), key=lambda z: abs(z[1] - sc))[:3]
    res = {"punteggio": sc, "stima_views": round(stima), "forchetta": [round(stima * 0.6), round(stima * 1.6)],
           "dettaglio": det, "video": chk, "simili": [f"{x['titolo']} ({x['views']} views, {s:.0f}/100)" for x, s in vicini],
           "affidabilita": f"r={r:.2f} su {len(st)} Reel: indicativa"}
    consigli = []
    if len(opzioni(a.domanda)) != 2: consigli.append("Riduci la domanda finale a 2 opzioni (A o B).")
    if not any(re.search(r"\d", o) for o in opzioni(a.domanda)): consigli.append("Se puoi, metti un numero nella scelta (misura, %, pollici): fa commentare con la propria risposta.")
    if "nicchia" in det["tema"]: consigli.append("Tema di nicchia: aggancialo a qualcosa che hanno tutti (es. «la tua macchina ce l'ha?»).")
    if dur and dur > 30: consigli.append("Sopra 30 s: taglia una frase, la gente guarda in media ~10 s.")
    if chk.get("fotogrammi_neri"): consigli.append("Ci sono fotogrammi neri: controlla i tagli.")
    if chk and not chk.get("frame0_ok", True): consigli.append("Il primo fotogramma è quasi nero: serve auto + testo al secondo 0.")
    res["consigli"] = consigli
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1)); return
    print(f"Punteggio: {sc}/100 · stima {res['stima_views']} views (tra {res['forchetta'][0]} e {res['forchetta'][1]})")
    for k, v in det.items(): print(f"  - {k}: {v}")
    if chk: print(f"  - video: {chk}")
    print("Reel simili:", "; ".join(res["simili"]))
    for c in consigli: print("→", c)
    print(f"({res['affidabilita']})")


if __name__ == "__main__":
    main()
