"""Tavola tecnica dello spremi-dentifricio (italiano e francese)."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch, Arc
RED = "#c0392b"; FILL = "#e3f3f1"
TXT = {
 "it": dict(file="disegno_spremi_dentifricio.pdf", png="disegno_spremi_dentifricio.png",
  title="Spremi-dentifricio", sub="misure in mm · stampa in piano, senza supporti · PLA · ~20 g · ~30–40 min",
  top="Vista dall'alto", sec="Sezione A–A (al centro)", slot="fessura 62 × 2,0", hole="foro Ø5\nper appenderlo",
  grip="incavi per le dita\n(arco R40, profondi 1,2)", cham="smusso d'invito\n1,5 × 45° sopra e sotto",
  steps_t="Passi in Fusion 360", steps=[
   "Schizzo sul piano XY: Asola centro-centro\n(Slot) lunga 86, larga 24 – oppure rettangolo\n86×24 con raccordi R12 agli angoli.",
   "Estrudi 12 mm.",
   "Fessura: rettangolo centrato 62 × 2,0,\nEstrudi – Taglia passante.",
   "Smusso 1,5 mm sui bordi della fessura,\nsopra e sotto (aiuta a infilare il tubetto).",
   "Foro Ø5 a 37,5 dal centro, Taglia passante.",
   "Incavi: cerchio R40 con centro a 51 mm dal\ncentro (fuori dal pezzo) sui due lati lunghi,\nTaglia passante (scava 1,2 mm).",
   "Esporta STL e stampa in piano.",
  ],
  use_t="Come si usa", use=[
   "Infila la parte piatta in fondo al tubetto nella fessura.",
   "Fai scorrere lo spremi verso il tappo: il dentifricio va avanti.",
   "Fessura 62 mm: va bene per tubetti larghi fino a ~60 mm in fondo.\nMisura il tuo tubetto! Se è più largo, aumenta la lunghezza\n(fessura +2, pezzo +2).",
   "Se scorre troppo largo: fessura 1,6. Se non entra: 2,4.",
  ]),
 "fr": dict(file="plan_presse_dentifrice_FR.pdf", png="plan_presse_dentifrice_FR.png",
  title="Presse-dentifrice", sub="cotes en mm · impression à plat, sans supports · PLA · ~20 g · ~30–40 min",
  top="Vue de dessus", sec="Coupe A–A (au centre)", slot="fente 62 × 2,0", hole="trou Ø5\npour l'accrocher",
  grip="creux pour les doigts\n(arc R40, profonds de 1,2)", cham="chanfrein d'entrée\n1,5 × 45° dessus et dessous",
  steps_t="Étapes dans Fusion 360", steps=[
   "Esquisse sur le plan XY : Rainure centre à centre\n(Slot) longue 86, large 24 – ou rectangle\n86×24 avec congés R12 aux coins.",
   "Extruder 12 mm.",
   "Fente : rectangle centré 62 × 2,0,\nExtruder – Couper traversant.",
   "Chanfrein 1,5 mm sur les bords de la fente,\ndessus et dessous (aide à insérer le tube).",
   "Trou Ø5 à 37,5 du centre, Couper traversant.",
   "Creux : cercle R40 avec centre à 51 mm du\ncentre (hors de la pièce) des deux côtés longs,\nCouper traversant (creuse 1,2 mm).",
   "Exporter en STL et imprimer à plat.",
  ],
  use_t="Utilisation", use=[
   "Glisser le bout plat du tube dans la fente.",
   "Faire coulisser le presse vers le bouchon : le dentifrice avance.",
   "Fente 62 mm : pour tubes larges jusqu'à ~60 mm au bout.\nMesure ton tube ! S'il est plus large, allonger\n(fente +2, pièce +2).",
   "Trop lâche : fente 1,6. Le tube n'entre pas : 2,4.",
  ]),
}
def dim(ax, x1, y1, x2, y2, t, off=0, fs=11):
    d = np.array([x2-x1, y2-y1], float); n = np.array([-d[1], d[0]])/np.linalg.norm(d)
    p1 = np.array([x1, y1]) + n*off; p2 = np.array([x2, y2]) + n*off
    if off:
        for a, b in (((x1, y1), p1), ((x2, y2), p2)):
            e = b + n*np.sign(off)*1.2; ax.plot([a[0], e[0]], [a[1], e[1]], color=RED, lw=0.6)
    ax.annotate("", p1, p2, arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.9, mutation_scale=9))
    ang = np.degrees(np.arctan2(d[1], d[0])); ang = ang-180 if ang > 90 else ang+180 if ang < -90 else ang
    ax.text(*((p1+p2)/2), t, ha="center", va="center", rotation=ang, fontsize=fs, color=RED, bbox=dict(fc="white", ec="none", pad=0.6))
def note(ax, x, y, t, tx, ty):
    ax.annotate(t, (x, y), (tx, ty), fontsize=10, arrowprops=dict(arrowstyle="->", lw=0.8),
                bbox=dict(fc="#fffbe6", ec="#d4b200", boxstyle="round,pad=0.3"))
def box(fig, rect, title, lines, numbered=True):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", fc="#f6f9ff", ec="#5577aa", transform=ax.transAxes))
    ax.text(0.03, 0.95, title, fontsize=14, weight="bold", va="top", transform=ax.transAxes)
    y = 0.84
    for i, l in enumerate(lines, 1):
        ax.text(0.03, y, f"{i}." if numbered else "•", fontsize=11, weight="bold", va="top", transform=ax.transAxes)
        ax.text(0.09, y, l, fontsize=11, va="top", transform=ax.transAxes)
        y -= (0.035 + 0.05*(1 + l.count("\n"))) * (0.62 if numbered else 1.0)
for lang, T in TXT.items():
    fig = plt.figure(figsize=(16.5, 11.7), dpi=110)
    fig.text(0.03, 0.955, T["title"], fontsize=24, weight="bold"); fig.text(0.03, 0.925, T["sub"], fontsize=12, color="#555")
    ax = fig.add_axes([0.02, 0.45, 0.6, 0.45]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-60, 60); ax.set_ylim(-28, 28)
    ax.set_title(T["top"], loc="left", fontsize=13, weight="bold")
    # contorno a pillola con incavi
    th = np.linspace(-np.pi/2, np.pi/2, 60)
    right = np.c_[31 + 12*np.cos(th), 12*np.sin(th)]
    xs = np.linspace(31, -31, 120); top = np.c_[xs, np.minimum(12, 51 - np.sqrt(np.clip(40**2 - xs**2, 0, None)))]
    left = np.c_[-31 - 12*np.cos(th[::-1]), 12*np.sin(th[::-1])]
    bot = np.c_[xs[::-1], -top[::-1, 1]]
    ax.add_patch(Polygon(np.r_[right, top, left, bot], fc=FILL, ec="k", lw=1.4))
    ax.add_patch(Rectangle((-31, -1), 62, 2, fc="white", ec="k", lw=1)); ax.add_patch(Rectangle((-32.5, -2.5), 65, 5, fc="none", ec="k", lw=0.6, ls="--"))
    ax.add_patch(Circle((37.5, 0), 2.5, fc="white", ec="k", lw=1))
    ax.plot([-58, 58], [0, 0], "-.", color="#888", lw=0.7); ax.plot([0, 0], [-26, 26], "-.", color="#888", lw=0.7)
    ax.text(-52, 1, "A", fontsize=12, weight="bold"); ax.text(55, 1, "A", fontsize=12, weight="bold")
    dim(ax, -43, -12, 43, -12, "86", off=-9); dim(ax, 43, -12, 43, 12, "24", off=-8)
    dim(ax, -31, 1, 31, 1, T["slot"], off=6, fs=10); dim(ax, 0, 0, 37.5, 0, "37,5", off=-5, fs=10)
    dim(ax, -43, 12, -31, 12, "R12", off=5, fs=9)
    note(ax, 37.5, 2.5, T["hole"], 44, 18); note(ax, 0, 10.8, T["grip"], -30, 21)
    ax2 = fig.add_axes([0.02, 0.08, 0.6, 0.3]); ax2.set_aspect("equal"); ax2.axis("off"); ax2.set_xlim(-22, 22); ax2.set_ylim(-4, 17)
    ax2.set_title(T["sec"], loc="left", fontsize=13, weight="bold")
    for s in (-1, 1):
        x0, x1 = s*1.0, s*10.8
        ax2.add_patch(Polygon([(x0 + s*1.5, 0), (x1, 0), (x1, 12), (x0 + s*1.5, 12), (x0, 10.5), (x0, 1.5)], fc=FILL, ec="k", lw=1.4))
    dim(ax2, -10.8, 0, -10.8, 12, "12", off=3, fs=10); dim(ax2, -1, 12, 1, 12, "2,0", off=3, fs=10)
    dim(ax2, -10.8, 0, 10.8, 0, "21,6 (24 − 2 × 1,2)", off=-2.5, fs=9)
    note(ax2, 1.6, 11.2, T["cham"], 9, 15)
    box(fig, [0.64, 0.42, 0.34, 0.48], T["steps_t"], T["steps"])
    box(fig, [0.64, 0.08, 0.34, 0.31], T["use_t"], T["use"], numbered=False)
    fig.savefig(T["file"]); fig.savefig(T["png"], facecolor="white"); plt.close(fig)
print("ok")
