"""Plans techniques (version FR)."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch, Wedge

LW = 1.4; FILL = "#eef2f7"; RED = "#c0392b"
def new(title, n):
    fig = plt.figure(figsize=(16.5, 11.7), dpi=110)  # A3 orizzontale
    fig.text(0.03, 0.955, title, fontsize=22, weight="bold")
    fig.text(0.03, 0.925, f"Lampe LED porte-bijoux · Planche {n}/6 · cotes en mm", fontsize=12, color="#555")
    return fig
def axis(fig, rect, xl, yl, t=None):
    ax = fig.add_axes(rect); ax.set_aspect("equal"); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis("off")
    if t: ax.set_title(t, fontsize=13, weight="bold", loc="left")
    return ax
def R(ax, x, y, w, h, **k): ax.add_patch(Rectangle((x, y), w, h, fc=k.pop("fc", FILL), ec="k", lw=k.pop("lw", LW), **k))
def C(ax, x, y, r, **k): ax.add_patch(Circle((x, y), r, fc=k.pop("fc", FILL), ec="k", lw=k.pop("lw", LW), **k))
def axe(ax, x1, y1, x2, y2): ax.plot([x1, x2], [y1, y2], "-.", color="#888", lw=0.8)
def dim(ax, x1, y1, x2, y2, t, off=0, fs=11):
    """quota: off sposta la linea di quota perpendicolarmente"""
    d = np.array([x2-x1, y2-y1], float); n = np.array([-d[1], d[0]])/np.linalg.norm(d)
    p1 = np.array([x1, y1]) + n*off; p2 = np.array([x2, y2]) + n*off
    if off:
        for a, b in (((x1, y1), p1), ((x2, y2), p2)):
            e = b + n*np.sign(off)*1.5
            ax.plot([a[0], e[0]], [a[1], e[1]], color=RED, lw=0.6)
    ax.annotate("", p1, p2, arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=0.9, mutation_scale=9))
    ang = np.degrees(np.arctan2(d[1], d[0])); ang = ang-180 if ang > 90 else ang+180 if ang < -90 else ang
    m = (p1+p2)/2
    ax.text(*m, t, ha="center", va="center", rotation=ang, fontsize=fs, color=RED,
            bbox=dict(fc="white", ec="none", pad=0.6))
def note(ax, x, y, t, tx, ty, fs=10):
    ax.annotate(t, (x, y), (tx, ty), fontsize=fs, arrowprops=dict(arrowstyle="->", lw=0.8),
                bbox=dict(fc="#fffbe6", ec="#d4b200", boxstyle="round,pad=0.3"))
def steps(fig, rect, title, lines):
    ax = fig.add_axes(rect); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", fc="#f6f9ff", ec="#5577aa", transform=ax.transAxes))
    ax.text(0.03, 0.96, title, fontsize=14, weight="bold", va="top", transform=ax.transAxes)
    y = 0.88
    for i, l in enumerate(lines, 1):
        ax.text(0.03, y, f"{i}.", fontsize=11, weight="bold", va="top", transform=ax.transAxes)
        ax.text(0.09, y, l, fontsize=11, va="top", transform=ax.transAxes, wrap=True)
        y -= 0.022 + 0.03 * (1 + l.count("\n"))

pdf = PdfPages("plans_techniques_fusion360_FR.pdf"); pngs = []
def save(fig, name):
    pdf.savefig(fig); fig.savefig(f"plans_fr/{name}.png", facecolor="white"); plt.close(fig); pngs.append(name)
import os; os.makedirs("plans_fr", exist_ok=True)

# ===================== TAVOLA 1: ASSIEME =====================
fig = new("1 · Assemblage (vue de face)", 1)
ax = axis(fig, [0.03, 0.05, 0.55, 0.85], (-110, 110), (-30, 220))
R(ax, -75, 0, 150, 22); R(ax, -15, 22, 30, 130)
ax.plot([-8, -8, 8, 8], [2, 152, 152, 2], "--", color="k", lw=0.7)
R(ax, -32.8, 190, 65.6, 6, fc="#e8e8e8")
R(ax, -50, 40, 100, 4, fc="#f3e3cc"); R(ax, -50, 44, 2.5, 3, fc="#f3e3cc"); R(ax, 47.5, 44, 2.5, 3, fc="#f3e3cc")
ax.add_patch(Polygon([(-19, 36), (19, 40), (-19, 40)], closed=False, fc="none", ec="none"))
ax.add_patch(Polygon([(-19, 40), (19, 40), (15, 36), (-15, 36)], fc=FILL, ec="k", lw=LW))
R(ax, -62, 113, 124, 14, fc="#f3e3cc"); R(ax, -62, 108, 3, 24, fc="#f3e3cc"); R(ax, 59, 108, 3, 24, fc="#f3e3cc")
ax.add_patch(Polygon([(-62, 150), (-42, 190), (42, 190), (62, 150)], fc="#fffbe9", ec="k", lw=LW))
R(ax, -18.5, 137, 37, 53, fc="none", ls=":")
dim(ax, -75, 0, 75, 0, "150", off=-14)
dim(ax, 75, 0, 75, 196, "196 (hauteur totale)", off=-28)
dim(ax, -75, 0, -75, 22, "22", off=12)
dim(ax, -15, 0, -15, 40, "40 (sous le plateau)", off=78)
dim(ax, -15, 0, -15, 120, "120 (axe de la barre)", off=95)
dim(ax, -62, 143, 62, 143, "Ø124", off=0, fs=10)
note(ax, 0, 90, "colonne Ø30\n(passage câbles Ø16)", 30, 80)
note(ax, 30, 44, "plateau boucles d'oreilles Ø100", 55, 60)
note(ax, 40, 120, "barre à bracelets\n2 bras Ø14", 70, 100)
note(ax, 30, 175, "abat-jour", 70, 185)
note(ax, 25, 194, "support MagSafe", 45, 212)
steps(fig, [0.62, 0.1, 0.35, 0.78], "Pièces et ordre de travail", [
    "Planche 2 – Plateau + colonne (une seule pièce).",
    "Planche 3 – Bras à bracelets (imprimer 2 fois).",
    "Planche 4 – Plateau rond à boucles d'oreilles.",
    "Planche 5 – Abat-jour avec moyeu pour la LED.",
    "Planche 6 – Support MagSafe (collé sur le dessus).",
    "Dans Fusion : un Composant par pièce\n(Assembler → Nouveau composant), pour\nexporter un STL par pièce.",
    "Travailler en mm : Paramètres du document\n→ Unités → mm.",
    "Jeu d'impression : là où deux pièces s'emboîtent,\nil y a déjà 0,3 mm de jeu sur le rayon\n(ex. trou Ø30,6 pour colonne Ø30).",
    "Export : clic droit sur le corps →\nEnregistrer en tant que maillage → STL.",
])
save(fig, "planche_1_assemblage")

# ===================== TAVOLA 2: VASSOIO + COLONNA =====================
fig = new("2 · Plateau + colonne", 2)
ax = axis(fig, [0.02, 0.37, 0.36, 0.53], (-95, 95), (-95, 95), "Vue de dessus")
ax.add_patch(FancyBboxPatch((-63, -63), 126, 126, boxstyle="round,pad=12", fc=FILL, ec="k", lw=LW))
ax.add_patch(FancyBboxPatch((-60, -60), 120, 120, boxstyle="round,pad=9", fc="white", ec="k", lw=0.9))
for a in (45, 135, 225, 315):
    t = np.radians(a); c, s = np.cos(t), np.sin(t)
    pts = [(-1.2*-s+0*c, -1.2*c), ]
    p = np.array([[0, -1.2], [95, -1.2], [95, 1.2], [0, 1.2]])
    rot = np.array([[c, -s], [s, c]]); ax.add_patch(Polygon(p@rot.T, fc="#d8dee8", ec="k", lw=0.8))
C(ax, 0, 0, 21); C(ax, 0, 0, 15); C(ax, 0, 0, 8, fc="white")
for x in (-40, 0, 40):
    for y in (-75, 72):
        R(ax, x-3, y, 6, 3, fc="white")
axe(ax, -90, 0, 90, 0); axe(ax, 0, -90, 0, 90)
dim(ax, -75, -75, 75, -75, "150", off=-10); dim(ax, 75, -75, 75, 75, "150", off=-10)
note(ax, 63, 63, "congés R12\nparoi 3", 55, 85)
note(ax, 35, 35, "4 séparations ép. 2,4\nh 12, à 45°", 20, 60)
note(ax, 40, -73, "3 encoches 6×4 par côté\n(x = −40, 0, +40)\npour poser les colliers", 10, -60)
ax2 = axis(fig, [0.37, 0.37, 0.30, 0.53], (-95, 95), (-15, 165), "Coupe de face")
R(ax2, -75, 0, 150, 22); R(ax2, -72, 6, 144, 16, fc="white"); R(ax2, -15, 6, 30, 146)
ax2.add_patch(Polygon([(-21, 6), (21, 6), (15, 12), (-15, 12)], fc=FILL, ec="k", lw=LW))
ax2.add_patch(Polygon([(-19, 40), (19, 40), (15, 36), (-15, 36)], fc=FILL, ec="k", lw=LW))
R(ax2, -8, 2, 16, 150, fc="white"); R(ax2, -75, 0, 150, 5, fc="#cfd6e0", ls="--")
C(ax2, 0, 120, 7.3, fc="white"); ax2.add_patch(Polygon([(-5.2, 125.2), (0, 130.3), (5.2, 125.2)], fc="white", ec="k", lw=0.8))
dim(ax2, -75, 0, -75, 22, "22", off=10); dim(ax2, -72, 0, -72, 6, "6", off=-6, fs=9)
dim(ax2, 15, 0, 15, 152, "152", off=-62); dim(ax2, -15, 0, -15, 120, "120", off=35)
dim(ax2, -15, 0, -15, 36, "36", off=20, fs=10); dim(ax2, -15, 152, 15, 152, "Ø30", off=-8)
dim(ax2, -19, 40, 19, 40, "Ø38", off=-10, fs=10); dim(ax2, -21, 6, 21, 6, "Ø42", off=8, fs=10)
note(ax2, 0, 80, "trou câbles Ø16\ntraversant, du dessous jusqu'en haut", 30, 95)
note(ax2, 40, 2.5, "rainure dessous\n12 large × 5 haute,\nd'un côté à l'autre", 45, 45)
note(ax2, 7, 122, "trou barre Ø14,6 traversant\nen forme de goutte : la pointe\nà 45° évite les supports", 25, 140)
steps(fig, [0.68, 0.06, 0.30, 0.84], "Étapes dans Fusion 360", [
    "Esquisse sur le plan XY : Rectangle centré\n150×150. Congé d'esquisse R12 aux coins.",
    "Extruder 22 mm.",
    "Coque (Modifier → Coque) : sélectionner la face\ndu dessus, épaisseur 3. Puis Appuyer/Tirer le\nfond intérieur de 3 vers le haut (fond total 6).",
    "Colonne : esquisse cercle Ø30 au centre du\nfond, Extruder jusqu'à z=152 (Joindre).",
    "Raccord à la base : Révolution d'un trapèze\nØ42→Ø30 haut 6. Collerette : Ø30→Ø38\nde z=36 à z=40 (soutient le plateau).",
    "Séparations : rectangle 95×2,4 depuis le centre,\nExtruder 12, Réseau circulaire ×4 à 45°.",
    "Trou câbles : cercle Ø16, Extruder – Couper\ntraversant (du dessous jusqu'en haut). Dessous :\nrectangle 150×12, Couper 5 (rainure).",
    "Trou barre : plan de construction latéral,\ncercle Ø14,6 à z=120, Couper traversant.\n(Une pointe à 45° en haut = goutte,\névite les supports.)",
    "Encoches colliers : 6×4 sur le bord, Couper.",
])
ax3 = fig.add_axes([0.03, 0.05, 0.6, 0.28]); ax3.axis("off")
ax3.text(0, 0.9, "Impression : debout, sans supports · PLA · couche 0,2 · 3 périmètres · remplissage 15–20 %\n"
         "Il faut une imprimante avec plateau ≥ 150×150 et hauteur ≥ 155 mm.", fontsize=12, va="top")
save(fig, "planche_2_plateau_colonne")

# ===================== TAVOLA 3: BRACCIO =====================
fig = new("3 · Bras à bracelets (×2)", 3)
ax = axis(fig, [0.04, 0.15, 0.55, 0.7], (-25, 95), (-30, 40), "Vue de côté")
R(ax, 0, -12, 3, 24); ax.add_patch(Polygon([(3, -12), (8, -7), (8, 7), (3, 12)], fc=FILL, ec="k", lw=LW))
R(ax, 8, -7, 45.5, 14); axe(ax, -5, 0, 62, 0)
dim(ax, 0, -12, 53.5, -12, "53,5", off=-10); dim(ax, 0, -12, 0, 12, "Ø24", off=8)
dim(ax, 53.5, -7, 53.5, 7, "Ø14", off=-8); dim(ax, 47, -7, 53.5, -7, "6,5", off=6, fs=9); dim(ax, 0, 12, 3, 12, "3", off=6, fs=9); dim(ax, 3, 12, 8, 12, "5", off=6, fs=9)
note(ax, 50, 3, "n'entre que de 6,5 mm dans la colonne :\nainsi il ne bloque pas le passage des câbles", 60, 28)
note(ax, 5, -9, "chanfrein à 45°\n(imprimable sans supports)", -22, -27)
steps(fig, [0.62, 0.2, 0.35, 0.6], "Étapes dans Fusion 360", [
    "Esquisse cercle Ø24, Extruder 3.",
    "Sur la face du dessus : cercle Ø14,\nExtruder 50,5 (total 53,5).",
    "Chanfrein 5 mm sur l'arête entre disque et\ntige (ou Lissage de Ø24 à Ø14).",
    "Imprimer debout, disque sur le plateau.\nEn imprimer 2.",
    "Mettre une goutte de colle dans le trou :\nil n'entre que de 6,5 mm, la colle le tient.",
])
save(fig, "planche_3_bras")

# ===================== TAVOLA 4: PIATTO =====================
fig = new("4 · Plateau boucles d'oreilles Ø100", 4)
ax = axis(fig, [0.02, 0.1, 0.42, 0.78], (-62, 62), (-62, 62), "Vue de dessus")
C(ax, 0, 0, 50); C(ax, 0, 0, 47.5, fc="#f7f9fc"); C(ax, 0, 0, 15.3, fc="white")
for r, n, d in ((44, 36, 0.9), (36, 30, 0.9), (28, 23, 0.6)):
    for i in range(n):
        t = 2*np.pi*(i + 0.5*(r == 36))/n; C(ax, r*np.cos(t), r*np.sin(t), d, fc="white", lw=0.6)
    ax.add_patch(Circle((0, 0), r, fc="none", ec="#999", lw=0.5, ls="-."))
axe(ax, -58, 0, 58, 0); axe(ax, 0, -58, 0, 58)
dim(ax, -50, -55, 50, -55, "Ø100", off=0); dim(ax, -15.3, 0, 15.3, 0, "Ø30,6", off=4, fs=10)
dim(ax, 0, 0, 44*np.cos(1.1), 44*np.sin(1.1), "R44", fs=9); dim(ax, 0, 0, 36*np.cos(2.0), 36*np.sin(2.0), "R36", fs=9)
dim(ax, 0, 0, 28*np.cos(-2.3), 28*np.sin(-2.3), "R28", fs=9)
ax2 = axis(fig, [0.44, 0.62, 0.25, 0.25], (-60, 60), (-12, 18), "Coupe")
R(ax2, -50, 0, 34.7, 4); R(ax2, 15.3, 0, 34.7, 4); R(ax2, -50, 4, 2.5, 3); R(ax2, 47.5, 4, 2.5, 3)
dim(ax2, 50, 0, 50, 4, "4", off=-6, fs=9); dim(ax2, 50, 4, 50, 7, "3", off=-6, fs=9); dim(ax2, -50, 7, -47.5, 7, "2,5", off=6, fs=9)
steps(fig, [0.7, 0.1, 0.28, 0.78], "Étapes dans Fusion 360", [
    "Cercle Ø100, Extruder 4.",
    "Trou central Ø30,6 : Extruder – Couper.",
    "Rebord : deux cercles Ø100 et Ø95 sur la\nface du dessus, Extruder l'anneau de 3.",
    "Un trou Ø1,8 à R44, Couper.\nRéseau circulaire : 36 copies.",
    "Un trou Ø1,8 à R36 (décalé d'un demi-pas),\nRéseau circulaire : 30 copies.",
    "Un trou Ø1,2 à R28 (petites puces),\nRéseau circulaire : 23 copies.",
    "Total 89 trous.\nImprimer à plat.",
])
save(fig, "planche_4_plateau")

# ===================== TAVOLA 5: PARALUME =====================
fig = new("5 · Abat-jour avec moyeu pour la LED", 5)
ax = axis(fig, [0.02, 0.1, 0.45, 0.78], (-80, 80), (-15, 82), "Coupe (hauteurs mesurées depuis le bord inférieur)")
ax.add_patch(Polygon([(-62, 13), (-42, 53), (42, 53), (62, 13), (60, 13), (40.2, 50.5), (-40.2, 50.5), (-60, 13)], fc=FILL, ec="k", lw=LW))
R(ax, -18.5, 0, 3.2, 53); R(ax, 15.3, 0, 3.2, 53)
for s in (-1, 1): R(ax, s*17 if s > 0 else -42, 43, 25, 10, fc="#d8dee8")
R(ax, -7, 36, 14, 14, fc="white", ls="--")
R(ax, 19, 50.5, 21, 2.5, fc="white", ls="--")
ax.add_patch(Rectangle((-16, 25), 3, 8, fc="#ffd27a", ec="#b8860b")); ax.add_patch(Rectangle((13, 25), 3, 8, fc="#ffd27a", ec="#b8860b"))
dim(ax, -62, 13, 62, 13, "Ø124", off=-14); dim(ax, -42, 53, 42, 53, "Ø84", off=8)
dim(ax, 62, 13, 62, 53, "40", off=-8); dim(ax, 18.5, 0, 18.5, 13, "13", off=-30, fs=10); dim(ax, -18.5, 0, 18.5, 0, "Ø37", off=-6, fs=10)
dim(ax, -18.5, 0, -18.5, 53, "53", off=8, fs=10); dim(ax, 60, 13, 62, 13, "", off=0)
note(ax, -14, 30, "ruban LED\nautour du moyeu", -75, 40)
note(ax, 0, 43, "fenêtre 14×14\n(ruban LED + câble MagSafe)", -30, 64)
note(ax, 30, 48, "3 rayons 25×3, h 10", 50, 64)
note(ax, 29, 52, "lumière câble MagSafe 14 × 21\n(de R19 à R40, entre deux rayons)", 20, 75)
note(ax, 16.5, 10, "trou Ø30,6 profond 50,5\n(s'emboîte sur la colonne)", -75, -8)
note(ax, 50, 30, "paroi 2 · 12 fentes 3×22", 35, -12)
steps(fig, [0.5, 0.08, 0.47, 0.8], "Étapes dans Fusion 360", [
    "Esquisse sur le plan XZ (de côté) : le profil\nde la moitié de l'abat-jour – trapèze de R62 en bas\nà R42 en haut, haut 40, paroi 2,\ndessus épaisseur 2,5.",
    "Révolution autour de l'axe Z (360°).",
    "Moyeu : cercle Ø37 sous le dessus,\nExtruder vers le bas 53 depuis le dessus.\nPuis cercle Ø30,6, Couper 50,5.",
    "Rayons : rectangle 25×3 depuis R17, Extruder 10\nsous le dessus, Réseau circulaire ×3.",
    "Fenêtre : rectangle 14×14 sur le moyeu, de 36\nà 50 mm du bord inférieur du moyeu, Couper\n(une seule paroi, entre deux rayons).",
    "Fentes décoratives : rectangle 3×22 sur la\nparoi, Couper, Réseau circulaire ×12.",
    "Lumière MagSafe dans le dessus, au-dessus de la\nfenêtre : large 14, de R19 à R40 (bouts ronds), Couper.",
    "Imprimer à l'envers (dessus sur le plateau),\nPLA blanc/naturel pour laisser passer la lumière.",
    "LED : ruban USB 5 V COB large 8 mm,\n~12 cm, enroulé sur le moyeu SOUS les rayons.",
])
save(fig, "planche_5_abat_jour")
# ===================== TAVOLA 6: SUPPORTO MAGSAFE =====================
fig = new("6 · Support MagSafe", 6)
ax = axis(fig, [0.02, 0.1, 0.4, 0.78], (-45, 45), (-45, 55), "Vue de dessus")
C(ax, 0, 0, 32.8); C(ax, 0, 0, 28.3, fc="white")
ax.add_patch(FancyBboxPatch((-7, 19), 14, 21, boxstyle="round,pad=0,rounding_size=7", fc="#cfd6e0", ec="k", lw=1))
R(ax, -6, 26, 12, 9, fc="#cfd6e0", lw=0)
axe(ax, -40, 0, 40, 0); axe(ax, 0, -40, 0, 48)
dim(ax, -32.8, -38, 32.8, -38, "Ø65,6"); dim(ax, -28.3, -5, 28.3, -5, "Ø56,6", fs=10)
dim(ax, 9, 19, 9, 40, "de R19 à R40", off=-10, fs=9); dim(ax, -7, 44, 7, 44, "14", fs=9)
note(ax, 0, 30, "lumière pour le câble\n(identique à celle de l'abat-jour)", -40, 48)
ax2 = axis(fig, [0.43, 0.6, 0.27, 0.25], (-40, 40), (-10, 16), "Coupe")
R(ax2, -32.8, 0, 4.5, 6); R(ax2, 28.3, 0, 4.5, 6); R(ax2, -28.3, 0, 56.6, 1.2)
dim(ax2, 32.8, 0, 32.8, 6, "6", off=-6, fs=9); dim(ax2, -28.3, 1.2, -28.3, 6, "4,8", off=-8, fs=9); dim(ax2, 0, 0, 0, 1.2, "1,2", off=-10, fs=9)
steps(fig, [0.71, 0.1, 0.27, 0.78], "Étapes dans Fusion 360", [
    "Cercle Ø65,6, Extruder 6.",
    "Sur la face du dessus : cercle Ø56,6,\nExtruder – Couper 4,8 (il reste un fond de 1,2).",
    "Lumière 14 × 21 (de R19 à R40) à\nbouts ronds, Couper traversant.",
    "MESURE ton chargeur ! Apple MagSafe :\n~Ø55,9 × ~5 mm. Logement = diamètre + 0,7\net profondeur = épaisseur − 0,2 (il doit\ndépasser un peu pour toucher le téléphone).",
    "Imprimer à plat. Coller sur l'abat-jour,\nlumière alignée avec celle de l'abat-jour.",
    "Câble : la prise USB-C descend par la lumière,\nentre dans la fenêtre du moyeu puis dans le\npassage Ø16 jusque sous la base.",
])
save(fig, "planche_6_support_magsafe")
pdf.close(); print(pngs)
