# QOBIYA — note di progetto

## Account
- Instagram: @212qobiya · TikTok: @212qobiya (collegati a Buffer, org "My organization")
- Buffer channel ID — Instagram 212qobiya: `6b0d80008541f09ecbf6325c` · TikTok 212qobiya: `6b0d81d18541f09ecbf652f5`
- Non pubblicare mai su @raisscustom.
- Media pubblici per Buffer: Hugging Face dataset `Moadrs/qobiya-media` (URL `https://huggingface.co/datasets/Moadrs/qobiya-media/resolve/main/<file>`)

## Voce (ElevenLabs)
- Voice ID: `SAEgqEoKAhh3ITNMHbOP` · modello: `eleven_v4` (stessa voce del video v6 approvato)
- Frasi in darija scritte in **arabo** (suonano meglio). Niente numeri/note nel testo.
- Video con voce IA → etichetta "AI generated" attiva su Instagram e TikTok.

## Strategia (fase 0, budget 0 €)
- Lista d'attesa: "Scrivi DROP in DM" → risposta con 3 domande (disegno, taglia, città).
- Obiettivo: 100 iscritti gratis → poi 1 campione Printful (Bella+Canvas 4719 nera, logo centro + MACHI MOCHKIL retro).
- Test lingua: Ep.01 IT (30/11) vs Ep.01 FR (2/12): vince chi fa più DROP / 1000 views.
- Prezzo lancio: 45 € iscritti (55 € pieno).

## File
- `social/` video e post pubblicati · `mockup/` foto Printful della felpa vera (Bella+Canvas 4719 nera) — usare sempre queste, non i disegni · `design/` file di stampa 4500×5400 · `brand/` logo
- `tools/make_ep.py <voice_id> <it|fr> <out.mp4>` rigenera l'Ep.01 (richiede Playwright + ffmpeg)
- `QOBIYA_kit_lancio.md` didascalie, calendario, risposte pronte
- `tools/make_video.py specs/<x>.json <it|fr> social/<out>.mp4` crea nuovi video (stile + voce + mockup veri)
- Musica: tutti i video usano la versione *_music.mp4 (base originale ElevenLabs in tools/music, mix con tools/add_music.sh)

## Mockup nuovi disegni senza Printful
`python3 tools/compose_mockup.py design/<nome>_retro_4500x5400.png <nome>` → `mockup/<nome>_back_flat.png` e `_back_model.png`
(usa blank_back_flat/model, felpa nera con retro vuoto; posizione calibrata su mm_back, verificata con mmtest).
Felpa bianca (white_*): il "QOBIYA" crema del logo sparisce → servono versioni con testo scuro per colori chiari.

## Video stock (dal 09/12)
- Fonte: Mixkit (mixkit.co). Usare SOLO clip con licenza **Stock Video Free** (data-license="videoFree" nella pagina del video). Le "Restricted" non si possono usare per un brand.
- Mai far sembrare le persone delle clip testimonial di Qobiya: luoghi, oggetti, persone lontane o di spalle.
- stock_bled_fr: clip Mixkit 4084 (aereo), 4625 (carrello bagagli), 4285 (cammelli) + mockup mm_dust.
