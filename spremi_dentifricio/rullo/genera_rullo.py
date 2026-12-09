"""Spremi-dentifricio a rullo: 3 pezzi (scatola, rullo, perno). Misure in mm.
Uso: pip install manifold3d trimesh numpy ; python3 genera_rullo.py
Assi: X = asse del rullo, Y = profondità (fronte = Y negativo), Z = altezza.
"""
import numpy as np, trimesh
from manifold3d import Manifold as M, CrossSection as CS
SEG = 96
# ---------------- PARAMETRI ----------------
D_RULLO, L_RULLO = 24, 66          # rullo Ø24, lungo 66
FESS_L, FESS_W, FESS_Y = 62, 2.4, 4.0   # fessura nel rullo: 62 × 2,4, spostata di 4 dall'asse (lascia libero il perno)
N_RIGHE, R_RIGA = 18, 1.0          # righe di presa sul rullo
D_PERNO = 6.0                      # perno Ø6
FORO_RULLO, FORO_PARETE = 6.7, 6.3 # il rullo gira libero, il perno resta fermo nelle pareti
PARETE, GIOCO_X = 3, 0.5
Z_ASSE = 24                        # altezza asse rullo
Y0, Y1 = -6, 25                    # scatola: fronte (aperto, il rullo sporge 6 mm) e retro
H_SCAT = 47
FONDO, TETTO = 3, 3
FESS_SUP = (-2, 2.5)               # fessura sul tetto da cui esce il tubetto (larga 4,5)

LI = L_RULLO + 2*GIOCO_X                      # larghezza interna 67
LE = LI + 2*PARETE                            # larghezza esterna 73
def box(x0, x1, y0, y1, z0, z1): return M.cube((x1-x0, y1-y0, z1-z0)).translate((x0, y0, z0))
def cyl_x(r, x0, x1, y=0, z=0, seg=SEG): return M.cylinder(x1-x0, r, r, seg).rotate((0, 90, 0)).translate((x0, y, z))

# ---------- SCATOLA (stampare sdraiata sul retro) ----------
sc = box(-LE/2, LE/2, Y0, Y1, 0, H_SCAT)
sc -= box(-LI/2, LI/2, Y0 - 1, Y1 - PARETE, FONDO, H_SCAT - TETTO)          # vano interno, fronte aperto
sc -= box(-LI/2, LI/2, FESS_SUP[0], FESS_SUP[1], H_SCAT - TETTO - 1, H_SCAT + 1)  # fessura tetto
# smussi d'invito sulla fessura del tetto
sm = M.hull(box(-LI/2, LI/2, FESS_SUP[0], FESS_SUP[1], H_SCAT - 1.5, H_SCAT - 1.49) + box(-LI/2, LI/2, FESS_SUP[0] - 1.5, FESS_SUP[1] + 1.5, H_SCAT, H_SCAT + 0.01))
sc -= sm.translate((0, 0, 0.005))
sc -= cyl_x(FORO_PARETE/2, -LE/2 - 1, LE/2 + 1, 0, Z_ASSE)                  # fori per il perno
# ---------- RULLO (stampare in piedi) ----------
R = D_RULLO/2
ru = M.cylinder(L_RULLO, R, R, SEG)                         # asse Z per costruirlo, poi lo giro
for i in range(N_RIGHE):
    t = 2*np.pi*i/N_RIGHE
    ru -= M.cylinder(L_RULLO - 6, R_RIGA, R_RIGA, 24).translate((R*np.cos(t), R*np.sin(t), 3))
ru -= M.cylinder(L_RULLO + 2, FORO_RULLO/2, FORO_RULLO/2, 48).translate((0, 0, -1))
ru -= box(-R - 1, R + 1, FESS_Y, FESS_Y + FESS_W, (L_RULLO - FESS_L)/2, (L_RULLO + FESS_L)/2)
rullo_stampa = ru                                         # come si stampa (in piedi)
rullo = ru.translate((0, 0, -L_RULLO/2)).rotate((0, 90, 0)).translate((0, 0, Z_ASSE))   # come si monta

# ---------- PERNO (stampare sdraiato: ha un lato piatto) ----------
L_PERNO = LE + 0.5
pe = cyl_x(D_PERNO/2, 0, L_PERNO, seg=48) + cyl_x(5.5, -2.5, 0, seg=48)          # testa Ø11 × 2,5
pe -= box(-5, L_PERNO + 1, -10, 10, -10, -D_PERNO/2 + 0.6)                        # piatto sotto (0,6 mm)
perno_stampa = pe
perno = pe.translate((-LE/2, 0, Z_ASSE))

parts = {"1_scatola": sc, "2_rullo": rullo_stampa, "3_perno": perno_stampa}
assieme = {"scatola": sc, "rullo": rullo, "perno": perno}

def tm(man):
    m = man.to_mesh()
    return trimesh.Trimesh(np.array(m.vert_properties)[:, :3], np.array(m.tri_verts), process=False)

if __name__ == "__main__":
    for k, v in parts.items():
        me = tm(v); me.export(k + ".stl")
        print(k, np.round(me.extents, 1), "watertight", me.is_watertight, "g~", round(me.volume/1000*1.24*0.8))
    print("interferenza rullo/scatola:", round((rullo ^ sc).volume(), 3), " perno/rullo:", round((perno ^ rullo).volume(), 3))
