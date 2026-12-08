# Lampada LED porta-gioielli (base 15 × 15 cm, altezza 19 cm)

![foto 3D](foto_3d_giorno.png)
![foto 3D sera](foto_3d_sera.png)
![anteprima](anteprima_3d.png)
![quote](disegno_quotato.png)

## Pezzi da stampare (file STL, misure in mm)
| # | File | Ingombro | Note di stampa |
|---|------|----------|----------------|
| 1 | `1_vassoio_colonna.stl` | 150 × 150 × 152 | in piedi, senza supporti (serve una stampante alta almeno 155 mm). Vassoio con 4 scomparti + colonna con canale per il cavo |
| 2 | `2_braccio_braccialetti_x2.stl` | Ø24 × 61,5 | **stampare 2 volte**, in verticale con il tappo sul piatto. Si infilano nei due lati della colonna |
| 3 | `3_piastra_orecchini.stl` | 44 × 124 × 7 | in piano. 50 fori Ø1,8 per orecchini a gancio e a perno. È stretta e messa di traverso così i braccialetti appesi le passano accanto |
| 4 | `4_paralume.stl` | Ø124 × 53 | **capovolto** (parte piatta sul piatto di stampa). In PLA bianco o "naturale" per far passare la luce |

Impostazioni consigliate: PLA, layer 0,2 mm, 3 perimetri, riempimento 15–20 %.
Il piano della stampante deve essere almeno 150 × 150 mm e alto almeno 155 mm (pezzo 1).
Per cambiare l'altezza basta modificare `H_COL` e `H_TOT` in `genera_modello.py`.

## Montaggio
1. Far passare il cavo del LED nella scanalatura sotto la base e su per il canale della colonna (Ø12).
2. Infilare la piastra orecchini dall'alto, girata di traverso rispetto alla barra: si appoggia sul colletto a 48 mm.
3. Inserire i 2 bracci nel foro a 95 mm (se troppo stretti, carta vetrata; se larghi, una goccia di colla).
4. Incollare l'anello/striscia LED sotto il tetto del paralume, far uscire il cavo dalla finestrella del mozzo e appoggiare il paralume sulla colonna.

![montaggio LED](montaggio_led_1.png)
![dettaglio paralume](montaggio_led_2.png)

**LED consigliato:** anello LED o striscia LED **USB 5 V** (o a batteria) – scaldano poco, adatti al PLA.
Non usare lampadine a incandescenza o alogene (il PLA si deforma oltre ~55 °C).

## Rifarla in Fusion 360
- Veloce: *Inserisci → Inserisci mesh* (STL) → tasto destro → *Converti mesh* in corpo solido.
- Meglio (per il progetto di scuola) ridisegnarla con le quote del disegno:
  1. **Vassoio:** schizzo quadrato 150×150 con raccordi R12 → *Estrudi* 22 → *Guscio* (shell) parete 3, fondo 6.
  2. **Divisori:** 4 rettangoli 2,4 mm in diagonale → *Estrudi* 12.
  3. **Colonna:** cerchio Ø30 al centro → *Estrudi* fino a 152. Foro Ø12 per il cavo (*Foro*/estrudi taglia).
  4. **Foro barra:** sul piano laterale, cerchio Ø14,6 a quota 95 → estrudi taglia "attraverso tutto".
  5. **Bracci:** cerchio Ø14 estruso 61,5 + disco Ø24 spessore 3 + *Smusso* 5.
  6. **Piastra orecchini:** rettangolo 44 × 124 con raccordi R10 e foro Ø30,6, estrudi 4; fori Ø1,8 con *Serie rettangolare* (5 × 5 per lato, passo 7,5 × 8).
  7. **Paralume:** schizzo del profilo (trapezio Ø124→Ø84, h 40, spessore 2) → *Rivoluzione*; mozzo Ø37 con foro Ø30,6.
- Tutte le misure sono parametri nel file `genera_modello.py`: cambiandoli e rilanciando lo script si rigenerano gli STL.

## Aggiornamento: caricatore MagSafe sopra + correzione canale cavi
- Nuovo pezzo `5_supporto_magsafe.stl`: si incolla sopra il paralume. Tasca Ø56,6 × 4,8 per il caricatore Apple MagSafe (~Ø55,9 × ~5 mm): **misurate il vostro** e cambiate `D_MAG`/`H_MAG` in `genera_modello.py` se serve.
- Il cavo del MagSafe passa dall'asola nel tetto del paralume, entra nella finestra del mozzo (ora 14×14) e scende nel canale della colonna (ora Ø16) fino sotto la base, insieme al cavo del LED. Infilare **prima** il cavo MagSafe (spina USB-C dall'alto), poi la striscia LED.
- **Correzione:** prima i due bracci entravano 14,5 mm nella colonna e bloccavano il canale del cavo. Ora entrano solo 6,5 mm (bracci lunghi 53,5): incollarli con una goccia di colla.
- File aggiornati da ristampare: tutti tranne il piatto/piastra orecchini.
