# QOBIYA — STATO (leggi solo questo per ripartire)

Aggiornato: 07/12/2026. Repo `moadrs/moadrs`, ramo `claude/vendita-marocco-hdouof`, cartella `qobiya/`.
Dettagli tecnici: `README.md` · calendario: `piano_contenuti.md` · numeri: `sfida_10k.md` · DROP: `lista_attesa.csv`.

## Chi e cosa
- L'utente (Moad) parla italiano, vive in Italia, residenza marocchina. Ha pochissimo tempo (5 min/giorno: risponde ai DM DROP e carica TikTok dal telefono). Scrivigli in **italiano semplice e breve**.
- Brand **Qobiya** (= felpa in darija): streetwear con frasi darija per marocchini in Marocco, Francia, Italia. Felpa Printful Bella+Canvas 4719 oversize, logo davanti, disegno dietro. Colori: **nero** e **crema** (Printful "Dust").
- Disegni: MACHI MOCHKIL (mm), ATAY, SAFI, MOUL TAXI, HCHOUMA, KHOYA. Mockup in `mockup/` (`*_dust_*` = crema).
- Lista d'attesa: "Scrivi DROP in DM" → 45 € invece di 55 €. **Zero spese finché non ci sono 100 iscritti.**
- Iscritti finora: 0 clienti veri (+ anasmellouki = famiglia, non conta).

## Sfida 10K follower (1/12/2026 → 30/01/2027)
Tappe: 300 il 16/12 · 1.500 il 31/12 · 5.000 il 15/01 · 10.000 il 30/01. Ultimo dato (07/12): IG 18 follower · TikTok 0 secondo Windsor (forse in ritardo), 7 video, 15 like.

## Pubblicazione
- Buffer org `6ae2e847be07eebe37a030ac` (fuso Europe/Rome). Max 10 post programmati per canale.
- **Instagram** 212qobiya `6b0d80008541f09ecbf6325c`: AUTOMATICO alle 19:00, 4–5 a settimana (type reel, shouldShareToFeed true).
- **TikTok** 212qobiya `6b0d81d18541f09ecbf652f5`: SOLO VIDEO, modalità PROMEMORIA (`schedulingType: notification`) alle 19:30. Da Buffer i video fanno 0 views; caricati a mano dal telefono 500+. Buffer manda all'utente la notifica alle 19:30. Mai ripubblicare lo stesso video.
- Media: Hugging Face dataset `Moadrs/qobiya-media` (`HfApi(token='hf_dummy')`, il proxy mette l'autenticazione). URL `https://huggingface.co/datasets/Moadrs/qobiya-media/resolve/main/<file>`.
- Video con voce IA → `isAiGenerated: true`.

## Formati che funzionano
- Scenette "Au bled" 10–15 s con voce (ElevenLabs voice `SAEgqEoKAhh3ITNMHbOP`, eleven_v4, darija in lettere arabe) + mockup veri.
- POV 7–10 s senza voce: modello di schiena con la felpa, scritta ironica darija (arabo) + traduzione FR, poi logo (`specs/pov_*.json`).
- **Decisione 07/12: si cambia modo.** Formato principale = POV corti 7–9 s CON voce (battuta darija del personaggio + commento FR), in francese, 1 video al giorno su TikTok. Lista in `piano_contenuti.md` (sezione POV con voce).
- **09/12 diagnosi:** TikTok media 2–3 s di visione, 0 follower dai video; IG skip 76% nei primi 3 s. Causa: video che sembrano pubblicità (mockup fermi). L'utente NON vuole clip amatoriali ("non professionale") e lascia decidere tutto a Claude.
- **09/12 test nuovo stile:** clip stock professionali Mixkit (solo licenza Free, vedi README) + testo POV + voce + mockup + logo. Primo: `stock_bled_fr_music.mp4` → TT 09/12 CARICATO a mano (al posto di atay_zia_it), IG 17/12. Il 10/12 confrontare tempo medio di visione con i POV (2,4 s): se meglio → farne di più.
- **10/12 piano Meta AI (adottato in parte):** solo reel (niente statici); domanda/voto in ogni reel; CTA "Segui per l'Ep. successivo" + DROP; voce FR + sottotitoli IT + darija a schermo; serie "Ho perso 8.000 €" (Ep.3 da fare); Dizionario in reel. Scartato: felpa indossata/"testata 7 giorni"/volto (non esiste campione, niente faccia, sarebbe falso) e reel 20–35 s (i dati dicono <15 s). Bio IG proposta all'utente. Controllo 24/12: successo = reel >300 views e ≥5 follower. Bio IG cambiata dall'utente (10/12). Felpa campione: **NO** (10/12) → si continua solo con mockup + clip stock, mai dire che la felpa esiste già o è stata provata.
- **10/12 risultato test stock:** stock_bled TT 65 views, 1,76 s medi (peggio dei POV 2,3 s). Tutti gli ultimi TT ~70 views. Decisione: **Instagram canale principale** (Ep.3 serie 8.000 €, Dizionario reel, voce FR + sottotitoli IT, voto in ogni reel); TikTok = stessi video, niente contenuti apposta. Utente ha detto SÌ ai 5 min/giorno di commenti TikTok; attività programmata "Promemoria commenti TikTok Qobiya" (trig_017u5Ze11YdmTwwSoZ2G9WU5) ogni giorno 12:41 con notifica push.
- **11/12 Ep. 3 "3 scelte"** (`ep03_scelte_fr_music.mp4`, voce FR + testo IT, 22 s, adattato dal copione Muse senza faccia né felpa vera): TT 11/12 CARICATO (inizio rifatto nero "3 cose", suono popolare al 10–15%; al posto di safi_souk_it), IG 19/12 programmato. Ep. 2 resta "Come nasce una felpa" (IG 14/12 IT, 18/12 FR).
- **11/12 follower TikTok = 0:** storia IG "Siamo anche su TikTok" (story_tiktok.png, link sticker) programmata 12/12 13:07; utente manda link TikTok su WhatsApp a 10–15 persone.
- Buffer: create_post funziona; edit_post e upload_asset negati (permessi) → non si possono modificare post esistenti.
- Ispirazione Club Maghreb: SOLO idee di formato, mai copiare frasi o disegni.
- Dati 07/12: TikTok manuale MOUL TAXI FR 565 views (migliore), ATAY FR 273, SAFI FR 76, Ep1 FR 73 (in calo). IG migliore "Qobiya è tornata" 334 views.
- Strumenti: `tools/make_video.py`, `tools/add_music.sh`, `tools/compose_mockup.py`, `tools/dark_design.py`. Usare sempre le versioni `*_music.mp4`.

## Regole fisse (mai violare)
- **MAI pubblicare o toccare @raisscustom** (Buffer canale `6ae2e93c2f1f5ed6480a8b87`, Windsor account `17841414174341954`). Qobiya su Windsor = `17841452436021567`.
- Non spendere soldi. Non chiedere mai chiavi API o password in chat.
- Niente faccia dell'utente. Niente stemma del Marocco.
- Windsor: scrivere solo risposte a commenti genuini (`reply_to_comment`). I DM non si leggono: l'utente manda screenshot. TikTok: numeri e commenti si leggono da Windsor (`tiktok_organic`, account 212qobiya); DM TikTok → screenshot.
- Commenti: risposta breve, lingua del commento + un tocco di darija, mai promettere date; per info → "scrivi DROP in DM".

## Attività automatiche (ogni volta in una sessione nuova che legge questo file)
- Controllo giornaliero 19:47: commenti, numeri, calendario.
- Domenica 16:47: preparazione video della settimana dopo.
- Ogni decisione importante presa in chat va scritta qui.
