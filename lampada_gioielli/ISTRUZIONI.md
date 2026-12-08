# Lampada LED porta-gioielli (max 15 × 15 × 15 cm)

![anteprima](anteprima_3d.png)
![quote](disegno_quotato.png)

## Pezzi da stampare (file STL, misure in mm)
| # | File | Ingombro | Note di stampa |
|---|------|----------|----------------|
| 1 | `1_vassoio_colonna.stl` | 150 × 150 × 112 | in piedi, senza supporti. Vassoio con 4 scomparti + colonna con canale per il cavo |
| 2 | `2_braccio_braccialetti_x2.stl` | Ø24 × 61,5 | **stampare 2 volte**, in verticale con il tappo sul piatto. Si infilano nei due lati della colonna |
| 3 | `3_piatto_orecchini.stl` | Ø103 × 7 | in piano. 54 fori Ø1,8 / Ø1,2 per orecchini a gancio e a perno |
| 4 | `4_paralume.stl` | Ø124 × 53 | **capovolto** (parte piatta sul piatto di stampa). In PLA bianco o "naturale" per far passare la luce |

Impostazioni consigliate: PLA, layer 0,2 mm, 3 perimetri, riempimento 15–20 %.
Il piano della stampante deve essere almeno 150 × 150 mm (pezzo 1).

## Montaggio
1. Far passare il cavo del LED nella scanalatura sotto la base e su per il canale della colonna (Ø12).
2. Infilare il piatto orecchini dall'alto: si appoggia sul colletto a 48 mm.
3. Inserire i 2 bracci nel foro a 85 mm (se troppo stretti, carta vetrata; se larghi, una goccia di colla).
4. Incollare l'anello/striscia LED sotto il tetto del paralume, far uscire il cavo dalla finestrella del mozzo e appoggiare il paralume sulla colonna.

**LED consigliato:** anello LED o striscia LED **USB 5 V** (o a batteria) – scaldano poco, adatti al PLA.
Non usare lampadine a incandescenza o alogene (il PLA si deforma oltre ~55 °C).

## Rifarla in Fusion 360
- Veloce: *Inserisci → Inserisci mesh* (STL) → tasto destro → *Converti mesh* in corpo solido.
- Meglio (per il progetto di scuola) ridisegnarla con le quote del disegno:
  1. **Vassoio:** schizzo quadrato 150×150 con raccordi R12 → *Estrudi* 22 → *Guscio* (shell) parete 3, fondo 6.
  2. **Divisori:** 4 rettangoli 2,4 mm in diagonale → *Estrudi* 12.
  3. **Colonna:** cerchio Ø30 al centro → *Estrudi* fino a 112. Foro Ø12 per il cavo (*Foro*/estrudi taglia).
  4. **Foro barra:** sul piano laterale, cerchio Ø14,6 a quota 85 → estrudi taglia "attraverso tutto".
  5. **Bracci:** cerchio Ø14 estruso 61,5 + disco Ø24 spessore 3 + *Smusso* 5.
  6. **Piatto:** cerchio Ø100 con foro Ø30,6, estrudi 4; fori Ø1,8 con *Serie circolare* (24 e 18 copie).
  7. **Paralume:** schizzo del profilo (trapezio Ø124→Ø84, h 40, spessore 2) → *Rivoluzione*; mozzo Ø37 con foro Ø30,6.
- Tutte le misure sono parametri nel file `genera_modello.py`: cambiandoli e rilanciando lo script si rigenerano gli STL.
