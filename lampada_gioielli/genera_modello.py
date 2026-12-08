"""Lampada LED porta-gioielli - ingombro max 150 x 150 x 150 mm.
Genera i file STL dei 4 pezzi (unita: millimetri).
Uso: pip install manifold3d trimesh numpy ; python3 genera_modello.py
"""
import numpy as np, trimesh, manifold3d as mf
from manifold3d import Manifold as M, CrossSection as CS

SEG = 96
G = 0.3  # gioco di accoppiamento per la stampa

# ---------------- PARAMETRI ----------------
LATO, H_VASS, R_ANG, PARETE, FONDO = 150, 22, 12, 3, 6
R_COL, H_COL, R_CAVO = 15, 152, 8          # colonna centrale + canale Ø16 (cavo LED + cavo MagSafe)
Z_BARRA, R_BARRA, L_BARRA = 95, 7, 124     # barra braccialetti
Z_PIATTO, SP_PIATTO = 48, 4               # piastra orecchini
LX_PIATTO, LY_PIATTO = 44, 124            # stretta in X: i braccialetti appesi le passano accanto
H_TOT = 190
# VARIANTE: "rettangolare" (piastra 44x124), "tondo60" (piatto Ø60), "tondo100" (piatto Ø100 piu' in basso, barra piu' in alto)
import os
VARIANTE = os.environ.get("VARIANTE", "rettangolare")
R_TONDO = 0
if VARIANTE == "tondo60":
    R_TONDO = 30
elif VARIANTE == "tondo100":
    R_TONDO, Z_PIATTO, Z_BARRA = 50, 40, 120

def cyl(h, r, r2=None, z=0):
    return M.cylinder(h, r, r if r2 is None else r2, SEG).translate((0, 0, z))

def rrect(lato, r):
    return CS.square((lato - 2*r, lato - 2*r), center=True).offset(r, circular_segments=SEG)

# ---------- 1) VASSOIO + COLONNA (un pezzo) ----------
vass = rrect(LATO, R_ANG).extrude(H_VASS)
vass -= rrect(LATO - 2*PARETE, R_ANG - PARETE).extrude(H_VASS).translate((0, 0, FONDO))
# 4 divisori diagonali -> 4 scomparti (anelli, orecchini, collane, varie)
for a in (45, 135, 225, 315):
    vass += M.cube((95, 2.4, H_VASS - FONDO - 4)).translate((0, -1.2, FONDO)).rotate((0, 0, a))
col = cyl(H_COL, R_COL)
col += cyl(4, R_COL + 4, R_COL, z=Z_PIATTO - 4)          # colletto conico che regge il piatto
col += cyl(6, R_COL + 6, R_COL, z=FONDO)                 # raccordo alla base
corpo = vass + col
corpo -= cyl(H_COL + 1, R_CAVO, z=2)                     # canale verticale per il cavo
corpo -= M.cube((LATO, 12, 5)).translate((0, -6, -0.01)) # scanalatura sotto per far uscire i cavi
corpo -= cyl(4.01, R_CAVO, z=-0.01)
# foro passante orizzontale per la barra (a goccia: stampabile senza supporti)
goccia = CS.circle(R_BARRA + G, SEG) + CS.square((R_BARRA + G, R_BARRA + G)).rotate(45)
corpo -= goccia.extrude(2*R_COL + 20).translate((0, 0, -R_COL - 10)).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((0, 0, Z_BARRA))
# piccole intaccature sul bordo superiore per appoggiare le collane
for x in (-40, 0, 40):
    corpo -= M.cube((6, LATO + 2, 4)).translate((x - 3, -LATO/2 - 1, H_VASS - 3))

# ---------- 2) BRACCIO BRACCIALETTI (stampare 2 volte, in verticale) ----------
# ogni braccio entra per 14.5 mm nel foro della colonna; con 2 bracci la barra e' lunga 124 mm
INNESTO = R_COL - R_CAVO - 0.5   # il braccio si ferma prima del canale cavi (non lo blocca)
L_BR = L_BARRA/2 - R_COL + INNESTO
barra = cyl(L_BR, R_BARRA)
barra += cyl(3, 12) + cyl(5, 12, R_BARRA, z=3)                       # tappo esterno con smusso 45 gradi

# ---------- 3) PIASTRA ORECCHINI (perpendicolare alla barra) ----------
piatto = CS.square((LX_PIATTO - 20, LY_PIATTO - 20), center=True).offset(10, circular_segments=SEG).extrude(SP_PIATTO)
bordo = CS.square((LX_PIATTO - 20, LY_PIATTO - 20), center=True).offset(10, circular_segments=SEG)
piatto += (bordo - bordo.offset(-2.5, circular_segments=SEG)).extrude(3).translate((0, 0, SP_PIATTO))  # bordino
piatto -= cyl(SP_PIATTO + 1, R_COL + G, z=-0.5)
for x in (-15, -7.5, 0, 7.5, 15):                 # 50 fori per orecchini a gancio e a perno
    for y in (24, 32, 40, 48, 56):
        for sy in (-1, 1):
            piatto -= cyl(SP_PIATTO + 2, 0.9, z=-1).translate((x, sy*y, 0))
if R_TONDO:  # piatto rotondo al posto della piastra
    piatto = cyl(SP_PIATTO, R_TONDO) - cyl(SP_PIATTO + 1, R_COL + G, z=-0.5)
    giri = [(R_TONDO - 6, 0.9), (R_TONDO - 14, 0.9), (R_TONDO - 22, 0.6)]
    for k, (r, d) in enumerate([g for g in giri if g[0] > R_COL + 5]):
        n = int(2*np.pi*r/7.5)
        for i in range(n):
            t = 2*np.pi*(i + 0.5*(k % 2))/n
            piatto -= cyl(SP_PIATTO + 2, d, z=-1).translate((r*np.cos(t), r*np.sin(t), 0))
    piatto += (cyl(3, R_TONDO) - cyl(3, R_TONDO - 2.5)).translate((0, 0, SP_PIATTO))  # bordino

# ---------- 4) PARALUME con mozzo (stampato capovolto) ----------
z0 = H_TOT - 40
par = cyl(40, 62, 42, z=z0) - cyl(40 - 2.5, 60, 40.2, z=z0 - 0.01)    # cono parete 2 mm
mozzo = cyl(H_TOT - (H_COL - 15), R_COL + 3.5, z=H_COL - 15) - cyl(H_TOT - (H_COL - 15) - 2.5, R_COL + G, z=H_COL - 15 - 0.01)
mozzo -= M.cube((14, 30, 14)).translate((-7, 0, H_TOT - 17))          # finestra: striscia LED + cavo MagSafe
for a in (0, 120, 240):                                               # razze
    par += M.cube((25, 3, 10)).translate((R_COL + 2, -1.5, H_TOT - 10)).rotate((0, 0, a))
par = par + mozzo
# fessure decorative di aerazione
for i in range(12):
    t = i*30
    par -= M.cube((3, 30, 22)).translate((-1.5, 38, z0 + 8)).rotate((0, 0, t))

# fessura nel tetto per il cavo del MagSafe (lato +Y, tra due razze)
D_MAG, H_MAG = 56.6, 4.8   # caricatore Apple MagSafe ~Ø55,9 × ~5 mm (+ gioco): MISURARE il proprio
fessura_mag = (CS.square((7, 14), center=True).translate((29.5, 0)) + CS.circle(7, SEG).translate((26, 0)) + CS.circle(7, SEG).translate((33, 0))).rotate(90)
par -= fessura_mag.extrude(10).translate((0, 0, H_TOT - 5))

# ---------- 5) SUPPORTO MAGSAFE (si incolla sopra il paralume) ----------
FONDO_MAG = 1.2
mag = cyl(FONDO_MAG + H_MAG, D_MAG/2 + 4.5)
mag -= cyl(H_MAG + 1, D_MAG/2, z=FONDO_MAG)
mag -= fessura_mag.extrude(20).translate((0, 0, -1))
mag -= M.cube((12, 30, H_MAG + 1)).translate((-6, 20, FONDO_MAG))   # uscita del cavo dal bordo

parts = {"1_vassoio_colonna": corpo, "2_braccio_braccialetti_x2": barra,
         ("3_piastra_orecchini" if not R_TONDO else "3_piatto_orecchini_tondo"): piatto, "4_paralume": par, "5_supporto_magsafe": mag}

def tm(man):
    m = man.to_mesh()
    return trimesh.Trimesh(np.array(m.vert_properties)[:, :3], np.array(m.tri_verts), process=False)

if __name__ == "__main__":
    import os
    out = os.path.dirname(os.path.abspath(__file__))
    if VARIANTE != "rettangolare":
        out = os.path.join(out, "variante_" + VARIANTE); os.makedirs(out, exist_ok=True)
    for k, v in parts.items():
        mesh = tm(v)
        mesh.export(os.path.join(out, k + ".stl"))
        print(k, "ingombro mm:", np.round(mesh.extents, 1), "watertight:", mesh.is_watertight,
              "volume cm3:", round(mesh.volume/1000, 1))
