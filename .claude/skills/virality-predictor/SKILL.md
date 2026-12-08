---
name: virality-predictor
description: Dà un punteggio 0-100 a un Reel di @raisscustom prima della pubblicazione e stima le views confrontandolo con i Reel già usciti (storico.json, dati Windsor). Usalo quando Moad chiede "quanto farà questo reel", "virality predictor", "punteggio", o prima di mettere un Reel in coda.
---

# Virality predictor RaissCustom

## Uso
```
python3 predici.py --gancio "<testo del gancio>" --domanda "<domanda finale A ou B ?>" --video <file.mp4>
python3 predici.py --storico   # come il modello valuta i Reel già usciti
```
`--json` per output macchina, `--no-astuce` se il Reel non ha un consiglio da salvare.

## Cosa misura (lezioni dai nostri dati)
- Domanda finale (40): 2 opzioni + numeri = più commenti (cerchi 18/19: 22 commenti). 3 opzioni = 0 commenti (alettone).
- Tema (20): universale (cerchi, pneus, colori) > medio (scarico, carbone) > nicchia (turbo, stage).
- Gancio (20): numero o domanda nel testo, auto + testo al secondo 0.
- Durata (12): meglio ≤ 20 s; la gente guarda ~10 s.
- Astuce da salvare (8).
Il video viene controllato in automatico: durata, voce subito, fotogrammi neri, primo fotogramma non vuoto.

## Aggiornare
Dopo ogni Reel pubblicato da almeno 3 giorni, aggiungi una riga a `storico.json` con i numeri Windsor (views, commenti, salvati, condivisioni, durata, domanda). La calibrazione si rifà da sola.

## Limiti
Pochi Reel (8 usati, i primi 2 esclusi perché l'account era appena nato) e un solo Reel virale: la stima è indicativa, non una promessa. I pesi sono stati scelti guardando questi stessi dati, quindi la correlazione mostrata è ottimistica: la verifica vera sono i prossimi Reel.
