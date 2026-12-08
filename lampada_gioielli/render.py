import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import genera_modello as g
from manifold3d import Manifold as M

R, Z = g.R_COL, g.Z_BARRA
br = g.parts["2_braccio_braccialetti_x2"]
arm1 = br.rotate((0, 90, 0)).translate((-(g.L_BARRA/2), 0, Z))   # cap at x=-62
arm2 = br.rotate((0, -90, 0)).translate((g.L_BARRA/2, 0, Z))
assembly = [(g.corpo, "#e8d9c4"), (arm1, "#c9a66b"), (arm2, "#c9a66b"),
            (g.piatto.translate((0, 0, g.Z_PIATTO)), "#d4af7a"), (g.par, "#fff6dc")]

def draw(ax, parts, elev, azim, light=True):
    L = np.array([0.4, -0.5, 0.8]); L /= np.linalg.norm(L)
    for man, col in parts:
        m = g.tm(man); tris = m.vertices[m.faces]
        sh = 0.45 + 0.55*np.clip(m.face_normals @ L, 0, 1)
        c = np.array(matplotlib.colors.to_rgb(col))
        pc = Poly3DCollection(tris, facecolors=np.clip(c[None]*sh[:, None], 0, 1), edgecolor="none")
        ax.add_collection3d(pc)
    ax.set_xlim(-100, 100); ax.set_ylim(-100, 100); ax.set_zlim(-5, 195)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev, azim); ax.axis("off")

fig = plt.figure(figsize=(14, 7.5), dpi=130)
ax = fig.add_subplot(121, projection="3d"); draw(ax, assembly, 18, -60)
ax.set_title("Lampada LED porta-gioielli – montata", fontsize=13)
# esploso
ex = [(g.corpo, "#e8d9c4"), (arm1.translate((-30, 0, 0)), "#c9a66b"), (arm2.translate((30, 0, 0)), "#c9a66b"),
      (g.piatto.translate((0, 0, g.Z_PIATTO + 10)), "#d4af7a"), (g.par.translate((0, 0, 25)), "#fff6dc")]
ax2 = fig.add_subplot(122, projection="3d"); draw(ax2, ex, 18, -60); ax2.set_zlim(-5, 220); ax2.set_xlim(-100,100); ax2.set_ylim(-100,100)
ax2.set_title("Esploso: 1 vassoio+colonna · 2 bracci (x2) · 3 piatto orecchini · 4 paralume", fontsize=10)
plt.tight_layout(); plt.savefig("anteprima_3d.png", facecolor="white")

# ---------- disegno quotato (vista frontale) ----------
fig, ax = plt.subplots(figsize=(11, 12), dpi=130)
def rect(x0, y0, w, h, c, **k): ax.add_patch(plt.Rectangle((x0, y0), w, h, fc=c, ec="k", lw=1.2, **k))
rect(-75, 0, 150, g.H_VASS, "#e8d9c4")                       # vassoio
rect(-R, g.H_VASS, 2*R, g.H_COL - g.H_VASS, "#e8d9c4")       # colonna
ax.plot([-6, -6, 6, 6], [2, g.H_COL, g.H_COL, 2], "k--", lw=0.8)  # canale cavo
rect(-g.LX_PIATTO/2, g.Z_PIATTO, g.LX_PIATTO, 4, "#d4af7a")
rect(-62, Z - 7, 124, 14, "#c9a66b")

for xc in (-62, 59): rect(xc, Z - 12, 3, 24, "#c9a66b")
ax.add_patch(plt.Polygon([(-62, g.H_TOT-40), (-42, g.H_TOT), (42, g.H_TOT), (62, g.H_TOT-40)], fc="#fff6dc", ec="k", lw=1.2))
rect(-18.5, g.H_COL-15, 37, g.H_TOT-g.H_COL+15, "none", ls=":")
for xx in (-30, 30): ax.add_patch(plt.Circle((xx, g.H_TOT-4), 2.5, color="#ffcc33"))
ax.text(0, g.H_TOT-7, "LED", ha="center", fontsize=9, color="#a07000")
def dim(x1, y1, x2, y2, t, off=(0, 0), rot=0):
    ax.annotate("", (x1, y1), (x2, y2), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text((x1+x2)/2 + off[0], (y1+y2)/2 + off[1], t, ha="center", va="center", fontsize=10, rotation=rot,
            bbox=dict(fc="white", ec="none", pad=1))
dim(-75, -12, 75, -12, "150 mm (base 150 × 150)")
dim(92, 0, 92, g.H_TOT, f"{g.H_TOT} mm altezza totale", rot=90)
dim(-62, 100, 62, 100, "barra braccialetti 124 mm  (Ø14)", off=(0, 0))
dim(-22, 62, 22, 62, "piastra orecchini 44 × 124", off=(0, 5))
dim(-62, g.H_TOT+12, 62, g.H_TOT+12, "paralume Ø124 → Ø84, h 40")
dim(-85, 0, -85, g.H_VASS, "22", off=(-6, 0))
dim(-88, 0, -88, Z, "95", off=(-6, 0))
dim(-100, 0, -100, g.Z_PIATTO, "48", off=(-6, 0))
dim(-15, 30, 15, 30, "Ø30", off=(0, 4))
ax.annotate("canale cavo Ø12\n(uscita sotto, sul retro)", (6, 20), (30, 32), fontsize=8, arrowprops=dict(arrowstyle="->"))
ax.annotate("4 scomparti\n(anelli, orecchini, collane…)", (50, 15), (40, -40), fontsize=8, arrowprops=dict(arrowstyle="->"))
ax.set_xlim(-115, 115); ax.set_ylim(-50, g.H_TOT+25); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Vista frontale quotata (mm)", fontsize=14)
plt.savefig("disegno_quotato.png", facecolor="white", bbox_inches="tight")
