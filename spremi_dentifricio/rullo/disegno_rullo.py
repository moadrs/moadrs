"""Tavola tecnica dello spremi-dentifricio a rullo (italiano e francese)."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch
RED = "#c0392b"; C1 = "#dfe4ea"; C2 = "#fde3c8"
TXT = {
"it": dict(file="disegno_spremi_rullo", title="Spremi-dentifricio a rullo",
 sub="misure in mm · 3 pezzi · PLA · ~55 g in tutto · ~2–3 h di stampa · nessun supporto",
 a="1 · Scatola – vista di fronte", b="1 · Scatola – sezione di fianco", c="2 · Rullo", d="3 · Perno",
 front="fronte aperto:\nil rullo sporge 6 mm", slot_top="fessura sul tetto 4,5\n(esce il tubetto)",
 hole="fori Ø6,3\nper il perno", ribs="18 righe Ø2\nper la presa", rslot="fessura 62 × 2,4\nspostata 4 mm dall'asse\n(lascia libero il foro)",
 bore="foro Ø6,7\n(gira libero)", flat="lato piatto 0,6\n(per stamparlo sdraiato)",
 steps_t="Passi in Fusion 360", steps=[
  "Scatola: rettangolo 73 × 31, Estrudi 47.\nGuscio togliendo la faccia davanti: pareti 3.",
  "Tetto: rettangolo 67 × 4,5 a 2 mm dal fronte\ndell'asse, Taglia 3 → fessura. Smusso 1,5.",
  "Fori Ø6,3 sui fianchi: asse a 24 da terra\ne 6 dal fronte. Taglia passante.",
  "Rullo: cerchio Ø24, Estrudi 66. Foro Ø6,7\nal centro, passante.",
  "Fessura rullo: rettangolo 2,4 di spessore a\n4 mm dall'asse, lungo 62, Taglia passante.",
  "Righe: cerchio Ø2 sul bordo, Estrudi – Taglia\n60, Serie circolare × 18.",
  "Perno: cerchio Ø6 lungo 73,5 + testa Ø11 × 2,5.\nTaglia 0,6 sotto per avere un lato piatto.",
 ],
 use_t="Montaggio e uso", use=[
  "Stampa: scatola sdraiata sul retro, rullo in piedi,\nperno sdraiato sul lato piatto.",
  "Metti il rullo nella scatola e infila il perno da un fianco\nall'altro (se balla: una goccia di colla sulla testa).",
  "Infila il fondo piatto del tubetto dalla fessura sul tetto\ne poi dentro la fessura del rullo.",
  "Gira il rullo con il pollice: il tubetto si arrotola.",
  "Tubetti larghi in fondo fino a ~60 mm: misura il tuo!",
 ]),
"fr": dict(file="plan_presse_rouleau_FR", title="Presse-dentifrice à rouleau",
 sub="cotes en mm · 3 pièces · PLA · ~55 g au total · ~2–3 h d'impression · sans supports",
 a="1 · Boîtier – vue de face", b="1 · Boîtier – coupe de côté", c="2 · Rouleau", d="3 · Axe",
 front="face avant ouverte :\nle rouleau dépasse de 6 mm", slot_top="fente sur le dessus 4,5\n(sortie du tube)",
 hole="trous Ø6,3\npour l'axe", ribs="18 rainures Ø2\npour la prise", rslot="fente 62 × 2,4\ndécalée de 4 mm de l'axe\n(laisse le trou libre)",
 bore="trou Ø6,7\n(tourne librement)", flat="côté plat 0,6\n(pour l'imprimer couché)",
 steps_t="Étapes dans Fusion 360", steps=[
  "Boîtier : rectangle 73 × 31, Extruder 47.\nCoque en retirant la face avant : parois 3.",
  "Dessus : rectangle 67 × 4,5 à 2 mm devant\nl'axe, Couper 3 → fente. Chanfrein 1,5.",
  "Trous Ø6,3 sur les côtés : axe à 24 du sol\net à 6 de l'avant. Couper traversant.",
  "Rouleau : cercle Ø24, Extruder 66. Trou Ø6,7\nau centre, traversant.",
  "Fente du rouleau : rectangle de 2,4 d'épaisseur\nà 4 mm de l'axe, long 62, Couper traversant.",
  "Rainures : cercle Ø2 sur le bord, Extruder –\nCouper 60, Réseau circulaire × 18.",
  "Axe : cercle Ø6 long 73,5 + tête Ø11 × 2,5.\nCouper 0,6 dessous pour un côté plat.",
 ],
 use_t="Montage et utilisation", use=[
  "Impression : boîtier couché sur le dos, rouleau debout,\naxe couché sur le côté plat.",
  "Mettre le rouleau dans le boîtier et passer l'axe d'un côté\nà l'autre (s'il bouge : une goutte de colle sur la tête).",
  "Passer le bout plat du tube par la fente du dessus,\npuis dans la fente du rouleau.",
  "Tourner le rouleau avec le pouce : le tube s'enroule.",
  "Tubes larges au bout jusqu'à ~60 mm : mesure le tien !",
 ]),
}
def dim(ax, x1, y1, x2, y2, t, off=0, fs=10):
    d = np.array([x2-x1, y2-y1], float); n = np.array([-d[1], d[0]])/np.linalg.norm(d)
    p1 = np.array([x1, y1]) + n*off; p2 = np.array([x2, y2]) + n*off
    if off:
        for a, b in (((x1, y1), p1), ((x2, y2), p2)):
            e = b + n*np.sign(off)*1.2; ax.plot([a[0], e[0]], [a[1], e[1]], color=RED, lw=0.6)
    ax.annotate("", p1, p2, arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.9, mutation_scale=8))
    ang = np.degrees(np.arctan2(d[1], d[0])); ang = ang-180 if ang > 90 else ang+180 if ang < -90 else ang
    ax.text(*((p1+p2)/2), t, ha="center", va="center", rotation=ang, fontsize=fs, color=RED, bbox=dict(fc="white", ec="none", pad=0.5))
def note(ax, x, y, t, tx, ty):
    ax.annotate(t, (x, y), (tx, ty), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8), bbox=dict(fc="#fffbe6", ec="#d4b200", boxstyle="round,pad=0.3"))
def axes(fig, r, xl, yl, t):
    ax = fig.add_axes(r); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_title(t, loc="left", fontsize=12, weight="bold"); return ax
def R(ax, x, y, w, h, fc=C1, **k): ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=k.pop("ec", "k"), lw=k.pop("lw", 1.3), **k))
def box(fig, rect, title, lines, num=True):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", fc="#f6f9ff", ec="#5577aa", transform=ax.transAxes))
    ax.text(0.03, 0.95, title, fontsize=13, weight="bold", va="top", transform=ax.transAxes); y = 0.85
    for i, l in enumerate(lines, 1):
        ax.text(0.03, y, f"{i}." if num else "•", fontsize=10, weight="bold", va="top", transform=ax.transAxes)
        ax.text(0.08, y, l, fontsize=10, va="top", transform=ax.transAxes); y -= 0.035 + 0.048*(1 + l.count("\n"))
for lang, T in TXT.items():
    fig = plt.figure(figsize=(16.5, 11.7), dpi=110)
    fig.text(0.03, 0.955, T["title"], fontsize=24, weight="bold"); fig.text(0.03, 0.925, T["sub"], fontsize=12, color="#555")
    # A: scatola di fronte
    ax = axes(fig, [0.02, 0.5, 0.3, 0.38], (-50, 50), (-12, 60), T["a"])
    R(ax, -36.5, 0, 73, 47); R(ax, -33.5, 3, 67, 41, fc="white")
    ax.add_patch(Circle((-35, 24), 3.15, fc="white", ec="k")); ax.add_patch(Circle((35, 24), 3.15, fc="white", ec="k"))
    R(ax, -33, 12, 66, 24, fc=C2)
    dim(ax, -36.5, 0, 36.5, 0, "73", off=-6); dim(ax, 36.5, 0, 36.5, 47, "47", off=-6)
    dim(ax, -36.5, 0, -36.5, 24, "24", off=6, fs=9); dim(ax, -33.5, 44, 33.5, 44, "67", off=5, fs=9)
    note(ax, 35, 24, T["hole"], 25, 53)
    # B: sezione di fianco (Y orizzontale: fronte a sinistra)
    ax = axes(fig, [0.32, 0.5, 0.3, 0.38], (-25, 45), (-12, 60), T["b"])
    ax.add_patch(Polygon([(-6, 0), (25, 0), (25, 47), (2.5, 47), (2.5, 44), (22, 44), (22, 3), (-6, 3)], fc=C1, ec="k", lw=1.3))
    R(ax, -6, 44, 4, 3)
    ax.add_patch(Circle((0, 24), 12, fc=C2, ec="k", lw=1.3)); ax.add_patch(Circle((0, 24), 3.35, fc="white", ec="k"))
    R(ax, -12, 28, 24, 2.4, fc="white", lw=0.8)
    dim(ax, -6, 0, 25, 0, "31", off=-6); dim(ax, -6, 0, -6, 47, "47", off=8, fs=9)
    dim(ax, -6, 47, -2, 47, "4", off=4, fs=8); dim(ax, -2, 47, 2.5, 47, "4,5", off=8, fs=8)
    dim(ax, -6, 24, 0, 24, "6", off=-17, fs=8); dim(ax, 0, 12, 0, 36, "Ø24", off=-16, fs=9)
    note(ax, -12, 20, T["front"], -24, -9); note(ax, 0, 46, T["slot_top"], 12, 54)
    # C: rullo
    ax = axes(fig, [0.02, 0.07, 0.3, 0.38], (-25, 25), (-40, 42), T["c"])
    ax.add_patch(Circle((0, 18), 12, fc=C2, ec="k", lw=1.3))
    for i in range(18):
        t = 2*np.pi*i/18; ax.add_patch(Circle((12*np.cos(t), 18 + 12*np.sin(t)), 1, fc="white", ec="k", lw=0.6))
    ax.add_patch(Circle((0, 18), 3.35, fc="white", ec="k")); R(ax, -13, 22, 26, 2.4, fc="white", lw=0.8)
    R(ax, -12, -38, 24, 66 * 0 + 0.01, fc="none", lw=0)
    dim(ax, -12, 18, 12, 18, "Ø24", off=-16, fs=9); dim(ax, 0, 18, 0, 22, "4", off=-15, fs=8)
    note(ax, 9, 23, T["rslot"], 8, 33); note(ax, 3, 16, T["bore"], -24, -2); note(ax, -12, 16, T["ribs"], -24, 6)
    ax2 = fig.add_axes([0.2, 0.07, 0.12, 0.22]); ax2.set_aspect("equal"); ax2.axis("off"); ax2.set_xlim(-16, 16); ax2.set_ylim(-5, 72)
    R(ax2, -12, 0, 24, 66, fc=C2); R(ax2, 4 - 12 + 8, 2, 2.4, 62, fc="white", lw=0.8)
    dim(ax2, 12, 0, 12, 66, "66", off=-4, fs=9); dim(ax2, -12, 2, -12, 64, "62", off=4, fs=8)
    # D: perno
    ax = axes(fig, [0.33, 0.12, 0.29, 0.18], (-8, 82), (-10, 12), T["d"])
    R(ax, -2.5, -5.5, 2.5, 11, fc=C2); R(ax, 0, -3, 73.5, 6, fc=C2); ax.plot([-2.5, 73.5], [-2.4, -2.4], "--", color="k", lw=0.6)
    dim(ax, 0, 3, 73.5, 3, "73,5", off=4); dim(ax, -2.5, -5.5, -2.5, 5.5, "Ø11", off=4, fs=8); dim(ax, 73.5, -3, 73.5, 3, "Ø6", off=-4, fs=8)
    note(ax, 40, -2.6, T["flat"], 45, -9)
    box(fig, [0.64, 0.45, 0.34, 0.45], T["steps_t"], T["steps"])
    box(fig, [0.64, 0.07, 0.34, 0.35], T["use_t"], T["use"], num=False)
    fig.savefig(T["file"] + ".pdf"); fig.savefig(T["file"] + ".png", facecolor="white"); plt.close(fig)
print("ok")
