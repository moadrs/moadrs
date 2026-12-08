"""Tavole tecniche (versione 2, piatto rotondo Ø100, con MagSafe) per ridisegnare la lampada in Fusion 360."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch, Wedge

LW = 1.4; FILL = "#eef2f7"; RED = "#c0392b"
def new(title, n):
    fig = plt.figure(figsize=(16.5, 11.7), dpi=110)  # A3 orizzontale
    fig.text(0.03, 0.955, title, fontsize=22, weight="bold")
    fig.text(0.03, 0.925, f"Lampada LED porta-gioielli · Tavola {n}/6 · misure in mm", fontsize=12, color="#555")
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

pdf = PdfPages("disegni_tecnici_fusion360.pdf"); pngs = []
def save(fig, name):
    pdf.savefig(fig); fig.savefig(f"disegni/{name}.png", facecolor="white"); plt.close(fig); pngs.append(name)
import os; os.makedirs("disegni", exist_ok=True)

# ===================== TAVOLA 1: ASSIEME =====================
fig = new("1 · Assieme (vista frontale)", 1)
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
dim(ax, 75, 0, 75, 196, "196 (altezza totale)", off=-28)
dim(ax, -75, 0, -75, 22, "22", off=12)
dim(ax, -15, 0, -15, 40, "40 (sotto il piatto)", off=78)
dim(ax, -15, 0, -15, 120, "120 (asse barra)", off=95)
dim(ax, -62, 143, 62, 143, "Ø124", off=0, fs=10)
note(ax, 0, 90, "colonna Ø30\n(canale cavi Ø16)", 30, 80)
note(ax, 30, 44, "piatto orecchini Ø100", 55, 60)
note(ax, 40, 120, "barra braccialetti\n2 bracci Ø14", 70, 100)
note(ax, 30, 175, "paralume", 70, 185)
note(ax, 25, 194, "supporto MagSafe", 45, 212)
steps(fig, [0.62, 0.1, 0.35, 0.78], "Pezzi e ordine di lavoro", [
    "Tavola 2 – Vassoio + colonna (un pezzo unico).",
    "Tavola 3 – Braccio braccialetti (stampare 2 volte).",
    "Tavola 4 – Piatto orecchini rotondo.",
    "Tavola 5 – Paralume con mozzo per il LED.",
    "Tavola 6 – Supporto MagSafe (si incolla sopra).",
    "In Fusion: un Componente per ogni pezzo\n(Assieme → Nuovo componente), così puoi\nesportare un STL per ciascuno.",
    "Lavora in mm: Impostazioni documento → Unità → mm.",
    "Gioco di stampa: dove due pezzi si infilano\nho già messo 0,3 mm di gioco sul raggio\n(es. foro Ø30,6 per colonna Ø30).",
    "Export: tasto destro sul corpo →\nSalva come mesh → STL.",
])
save(fig, "tavola_1_assieme")

# ===================== TAVOLA 2: VASSOIO + COLONNA =====================
fig = new("2 · Vassoio + colonna", 2)
ax = axis(fig, [0.02, 0.37, 0.36, 0.53], (-95, 95), (-95, 95), "Vista dall'alto")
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
note(ax, 63, 63, "raccordi R12\nparete 3", 55, 85)
note(ax, 35, 35, "4 divisori sp. 2,4\nh 12, a 45°", 20, 60)
note(ax, 40, -73, "3 tacche 6×4 per lato\n(x = −40, 0, +40)\nper appoggiare collane", 10, -60)
ax2 = axis(fig, [0.37, 0.37, 0.30, 0.53], (-95, 95), (-15, 165), "Sezione frontale")
R(ax2, -75, 0, 150, 22); R(ax2, -72, 6, 144, 16, fc="white"); R(ax2, -15, 6, 30, 146)
ax2.add_patch(Polygon([(-21, 6), (21, 6), (15, 12), (-15, 12)], fc=FILL, ec="k", lw=LW))
ax2.add_patch(Polygon([(-19, 40), (19, 40), (15, 36), (-15, 36)], fc=FILL, ec="k", lw=LW))
R(ax2, -8, 2, 16, 150, fc="white"); R(ax2, -75, 0, 150, 5, fc="#cfd6e0", ls="--")
C(ax2, 0, 120, 7.3, fc="white"); ax2.add_patch(Polygon([(-5.2, 125.2), (0, 130.3), (5.2, 125.2)], fc="white", ec="k", lw=0.8))
dim(ax2, -75, 0, -75, 22, "22", off=10); dim(ax2, -72, 0, -72, 6, "6", off=-6, fs=9)
dim(ax2, 15, 0, 15, 152, "152", off=-62); dim(ax2, -15, 0, -15, 120, "120", off=35)
dim(ax2, -15, 0, -15, 36, "36", off=20, fs=10); dim(ax2, -15, 152, 15, 152, "Ø30", off=-8)
dim(ax2, -19, 40, 19, 40, "Ø38", off=-10, fs=10); dim(ax2, -21, 6, 21, 6, "Ø42", off=8, fs=10)
note(ax2, 0, 80, "foro cavi Ø16\npassante, da sotto fino in cima", 30, 95)
note(ax2, 40, 2.5, "scanalatura sotto\n12 larga × 5 alta,\nda lato a lato", 45, 45)
note(ax2, 7, 122, "foro barra Ø14,6\npassante (a goccia)", 30, 138)
steps(fig, [0.68, 0.06, 0.30, 0.84], "Passi in Fusion 360", [
    "Schizzo sul piano XY: Rettangolo centrato\n150×150. Raccordo schizzo R12 agli angoli.",
    "Estrudi 22 mm.",
    "Guscio (Modifica → Guscio): seleziona la faccia\nsopra, spessore 3. Poi Premi/Tira il fondo\ninterno di 3 in su (fondo totale 6).",
    "Colonna: schizzo cerchio Ø30 al centro sul\nfondo, Estrudi fino a z=152 (Unisci).",
    "Raccordo alla base: Rivoluzione di un trapezio\nØ42→Ø30 alto 6. Colletto: Ø30→Ø38\nda z=36 a z=40 (regge il piatto).",
    "Divisori: rettangolo 95×2,4 dal centro,\nEstrudi 12, Serie circolare ×4 a 45°.",
    "Foro cavi: cerchio Ø16, Estrudi – Taglia\npassante (da sotto fino in cima). Sotto:\nrettangolo 150×12, Taglia 5 (scanalatura).",
    "Foro barra: piano di costruzione laterale,\ncerchio Ø14,6 a z=120, Taglia passante.\n(Una punta a 45° in alto evita i supporti.)",
    "Tacche collane: 6×4 sul bordo, Taglia.",
])
ax3 = fig.add_axes([0.03, 0.05, 0.6, 0.28]); ax3.axis("off")
ax3.text(0, 0.9, "Stampa: in piedi, senza supporti · PLA · layer 0,2 · 3 perimetri · riempimento 15–20 %\n"
         "Serve una stampante con piano ≥ 150×150 e altezza ≥ 155 mm.", fontsize=12, va="top")
save(fig, "tavola_2_vassoio_colonna")

# ===================== TAVOLA 3: BRACCIO =====================
fig = new("3 · Braccio braccialetti (×2)", 3)
ax = axis(fig, [0.04, 0.15, 0.55, 0.7], (-25, 95), (-30, 40), "Vista laterale")
R(ax, 0, -12, 3, 24); ax.add_patch(Polygon([(3, -12), (8, -7), (8, 7), (3, 12)], fc=FILL, ec="k", lw=LW))
R(ax, 8, -7, 45.5, 14); axe(ax, -5, 0, 62, 0)
dim(ax, 0, -12, 53.5, -12, "53,5", off=-10); dim(ax, 0, -12, 0, 12, "Ø24", off=8)
dim(ax, 53.5, -7, 53.5, 7, "Ø14", off=-8); dim(ax, 47, -7, 53.5, -7, "6,5", off=6, fs=9); dim(ax, 0, 12, 3, 12, "3", off=6, fs=9); dim(ax, 3, 12, 8, 12, "5", off=6, fs=9)
note(ax, 50, 3, "entra solo 6,5 mm nella colonna:\ncosì non blocca il canale dei cavi", 60, 28)
note(ax, 5, -9, "smusso a 45°\n(stampabile senza supporti)", -22, -27)
steps(fig, [0.62, 0.2, 0.35, 0.6], "Passi in Fusion 360", [
    "Schizzo cerchio Ø24, Estrudi 3.",
    "Sulla faccia sopra: cerchio Ø14,\nEstrudi 50,5 (totale 53,5).",
    "Smusso 5 mm sullo spigolo tra disco e\nperno (o Loft da Ø24 a Ø14).",
    "Stampa in verticale, disco sul piatto.\nStampane 2.",
    "Mettere una goccia di colla nel foro:\nentra solo 6,5 mm e così resta fermo.",
])
save(fig, "tavola_3_braccio")

# ===================== TAVOLA 4: PIATTO =====================
fig = new("4 · Piatto orecchini Ø100", 4)
ax = axis(fig, [0.02, 0.1, 0.42, 0.78], (-62, 62), (-62, 62), "Vista dall'alto")
C(ax, 0, 0, 50); C(ax, 0, 0, 47.5, fc="#f7f9fc"); C(ax, 0, 0, 15.3, fc="white")
for r, n, d in ((44, 36, 0.9), (36, 30, 0.9), (28, 23, 0.6)):
    for i in range(n):
        t = 2*np.pi*(i + 0.5*(r == 36))/n; C(ax, r*np.cos(t), r*np.sin(t), d, fc="white", lw=0.6)
    ax.add_patch(Circle((0, 0), r, fc="none", ec="#999", lw=0.5, ls="-."))
axe(ax, -58, 0, 58, 0); axe(ax, 0, -58, 0, 58)
dim(ax, -50, -55, 50, -55, "Ø100", off=0); dim(ax, -15.3, 0, 15.3, 0, "Ø30,6", off=4, fs=10)
dim(ax, 0, 0, 44*np.cos(1.1), 44*np.sin(1.1), "R44", fs=9); dim(ax, 0, 0, 36*np.cos(2.0), 36*np.sin(2.0), "R36", fs=9)
dim(ax, 0, 0, 28*np.cos(-2.3), 28*np.sin(-2.3), "R28", fs=9)
ax2 = axis(fig, [0.44, 0.62, 0.25, 0.25], (-60, 60), (-12, 18), "Sezione")
R(ax2, -50, 0, 34.7, 4); R(ax2, 15.3, 0, 34.7, 4); R(ax2, -50, 4, 2.5, 3); R(ax2, 47.5, 4, 2.5, 3)
dim(ax2, 50, 0, 50, 4, "4", off=-6, fs=9); dim(ax2, 50, 4, 50, 7, "3", off=-6, fs=9); dim(ax2, -50, 7, -47.5, 7, "2,5", off=6, fs=9)
steps(fig, [0.7, 0.1, 0.28, 0.78], "Passi in Fusion 360", [
    "Cerchio Ø100, Estrudi 4.",
    "Foro centrale Ø30,6: Estrudi – Taglia.",
    "Bordino: due cerchi Ø100 e Ø95 sulla\nfaccia sopra, Estrudi l'anello 3.",
    "Un foro Ø1,8 a R44, Taglia.\nSerie circolare: 36 copie.",
    "Un foro Ø1,8 a R36 (ruotato di mezzo\npasso), Serie circolare: 30 copie.",
    "Un foro Ø1,2 a R28 (per perni piccoli),\nSerie circolare: 23 copie.",
    "Totale 89 fori.\nStampa in piano.",
])
save(fig, "tavola_4_piatto")

# ===================== TAVOLA 5: PARALUME =====================
fig = new("5 · Paralume con mozzo per il LED", 5)
ax = axis(fig, [0.02, 0.1, 0.45, 0.78], (-80, 80), (-15, 82), "Sezione (le quote in altezza partono dal bordo inferiore)")
ax.add_patch(Polygon([(-62, 13), (-42, 53), (42, 53), (62, 13), (60, 13), (40.2, 50.5), (-40.2, 50.5), (-60, 13)], fc=FILL, ec="k", lw=LW))
R(ax, -18.5, 0, 3.2, 53); R(ax, 15.3, 0, 3.2, 53)
for s in (-1, 1): R(ax, s*17 if s > 0 else -42, 43, 25, 10, fc="#d8dee8")
R(ax, -7, 36, 14, 14, fc="white", ls="--")
R(ax, 19, 50.5, 21, 2.5, fc="white", ls="--")
ax.add_patch(Rectangle((-16, 25), 3, 8, fc="#ffd27a", ec="#b8860b")); ax.add_patch(Rectangle((13, 25), 3, 8, fc="#ffd27a", ec="#b8860b"))
dim(ax, -62, 13, 62, 13, "Ø124", off=-14); dim(ax, -42, 53, 42, 53, "Ø84", off=8)
dim(ax, 62, 13, 62, 53, "40", off=-8); dim(ax, 18.5, 0, 18.5, 13, "13", off=-30, fs=10); dim(ax, -18.5, 0, 18.5, 0, "Ø37", off=-6, fs=10)
dim(ax, -18.5, 0, -18.5, 53, "53", off=8, fs=10); dim(ax, 60, 13, 62, 13, "", off=0)
note(ax, -14, 30, "striscia LED\nattorno al mozzo", -75, 40)
note(ax, 0, 43, "finestra 14×14\n(striscia LED + cavo MagSafe)", -30, 64)
note(ax, 30, 48, "3 razze 25×3, h 10", 50, 64)
note(ax, 29, 52, "asola cavo MagSafe 14 × 21\n(da R19 a R40, tra due razze)", 20, 75)
note(ax, 16.5, 10, "foro Ø30,6 profondo 50,5\n(entra sulla colonna)", -75, -8)
note(ax, 50, 30, "parete 2 · 12 fessure 3×22", 35, -12)
steps(fig, [0.5, 0.08, 0.47, 0.8], "Passi in Fusion 360", [
    "Schizzo sul piano XZ (di fianco): il profilo a\nmetà del paralume – trapezio da R62 in basso\na R42 in alto, alto 40, spessore parete 2,\ntetto spessore 2,5.",
    "Rivoluzione attorno all'asse Z (360°).",
    "Mozzo: cerchio Ø37 sotto il tetto,\nEstrudi verso il basso 53 dal tetto.\nPoi cerchio Ø30,6, Taglia 50,5.",
    "Razze: rettangolo 25×3 da R17, Estrudi 10\nsotto il tetto, Serie circolare ×3.",
    "Finestra: rettangolo 14×14 sul mozzo, da 36\na 50 mm dal bordo inferiore del mozzo, Taglia\n(solo una parete, tra due razze).",
    "Fessure decorative: rettangolo 3×22 sulla\nparete, Taglia, Serie circolare ×12.",
    "Asola MagSafe nel tetto, sopra la finestra:\nlarga 14, da R19 a R40 (estremi tondi), Taglia.",
    "Stampa capovolto (tetto sul piatto),\nPLA bianco/naturale per far passare la luce.",
    "LED: striscia USB 5 V COB larga 8 mm,\n~12 cm, avvolta sul mozzo SOTTO le razze.",
])
save(fig, "tavola_5_paralume")
# ===================== TAVOLA 6: SUPPORTO MAGSAFE =====================
fig = new("6 · Supporto MagSafe", 6)
ax = axis(fig, [0.02, 0.1, 0.4, 0.78], (-45, 45), (-45, 55), "Vista dall'alto")
C(ax, 0, 0, 32.8); C(ax, 0, 0, 28.3, fc="white")
ax.add_patch(FancyBboxPatch((-7, 19), 14, 21, boxstyle="round,pad=0,rounding_size=7", fc="#cfd6e0", ec="k", lw=1))
R(ax, -6, 26, 12, 9, fc="#cfd6e0", lw=0)
axe(ax, -40, 0, 40, 0); axe(ax, 0, -40, 0, 48)
dim(ax, -32.8, -38, 32.8, -38, "Ø65,6"); dim(ax, -28.3, -5, 28.3, -5, "Ø56,6", fs=10)
dim(ax, 9, 19, 9, 40, "da R19 a R40", off=-10, fs=9); dim(ax, -7, 44, 7, 44, "14", fs=9)
note(ax, 0, 30, "asola per il cavo\n(uguale a quella nel paralume)", -40, 48)
ax2 = axis(fig, [0.43, 0.6, 0.27, 0.25], (-40, 40), (-10, 16), "Sezione")
R(ax2, -32.8, 0, 4.5, 6); R(ax2, 28.3, 0, 4.5, 6); R(ax2, -28.3, 0, 56.6, 1.2)
dim(ax2, 32.8, 0, 32.8, 6, "6", off=-6, fs=9); dim(ax2, -28.3, 1.2, -28.3, 6, "4,8", off=-8, fs=9); dim(ax2, 0, 0, 0, 1.2, "1,2", off=-10, fs=9)
steps(fig, [0.71, 0.1, 0.27, 0.78], "Passi in Fusion 360", [
    "Cerchio Ø65,6, Estrudi 6.",
    "Sulla faccia sopra: cerchio Ø56,6,\nEstrudi – Taglia 4,8 (resta un fondo 1,2).",
    "Asola 14 × 21 (da R19 a R40) con\nestremi tondi, Taglia passante.",
    "MISURA il tuo caricatore! Apple MagSafe:\n~Ø55,9 × ~5 mm. Tasca = diametro + 0,7\ne profondità = spessore − 0,2 (deve\nsporgere un pelo per toccare il telefono).",
    "Stampa in piano. Incolla sul paralume con\nl'asola sopra l'asola del paralume.",
    "Cavo: la spina USB-C scende dall'asola,\nentra nella finestra del mozzo e giù nel\ncanale Ø16 fino sotto la base.",
])
save(fig, "tavola_6_supporto_magsafe")
pdf.close(); print(pngs)
