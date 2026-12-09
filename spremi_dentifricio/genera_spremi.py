"""Spremi-dentifricio a fessura (da far scorrere lungo il tubetto). Misure in mm.
Uso: pip install manifold3d trimesh numpy ; python3 genera_spremi.py
"""
import numpy as np, trimesh
from manifold3d import Manifold as M, CrossSection as CS
SEG = 96
# ---------------- PARAMETRI ----------------
L, P, H = 86, 24, 12        # lunghezza, profondità, spessore del corpo
R_EST = 12                  # estremità arrotondate (= P/2: forma a pillola)
FL, FW = 62, 2.0            # fessura: lunga 62 (tubetti fino a ~60 mm), larga 2,0
SM = 1.5                    # smusso d'invito sui bordi della fessura (sopra e sotto)
D_FORO = 5                  # foro per appenderlo (centro a 37,5 dal centro)
X_FORO = (FL/2 + L/2)/2 + 0.5

def pill(l, p, r):
    return CS.square((l - 2*r, p - 2*r), center=True).offset(r, circular_segments=SEG)

corpo = pill(L, P, R_EST).extrude(H)
fessura = CS.square((FL, FW), center=True)
corpo -= fessura.extrude(H + 2).translate((0, 0, -1))
# smussi d'invito: tronco di piramide sopra e sotto (sezione a imbuto)
imbuto = M.hull(fessura.extrude(0.01).translate((0, 0, SM)) + CS.square((FL + 2*SM, FW + 2*SM), center=True).extrude(0.01))
corpo -= imbuto.translate((0, 0, -0.01))
corpo -= imbuto.mirror((0, 0, 1)).translate((0, 0, H + 0.01))
corpo -= M.cylinder(H + 2, D_FORO/2, D_FORO/2, SEG).translate((X_FORO, 0, -1))
# leggera impugnatura: due incavi per le dita sui lati lunghi
for s in (-1, 1):
    corpo -= M.cylinder(H + 2, 40, 40, 192).translate((0, s*(P/2 + 40 - 1.2), -1))

def tm(man):
    m = man.to_mesh()
    return trimesh.Trimesh(np.array(m.vert_properties)[:, :3], np.array(m.tri_verts), process=False)

if __name__ == "__main__":
    mesh = tm(corpo); mesh.export("spremi_dentifricio.stl")
    print("ingombro", np.round(mesh.extents, 2), "watertight", mesh.is_watertight, "vol cm3", round(mesh.volume/1000, 1),
          "g PLA ~", round(mesh.volume/1000*1.24*0.75))
