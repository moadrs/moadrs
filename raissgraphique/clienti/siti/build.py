# genera i siti bozza: python3 build.py
import os, html
B=[
 dict(slug='cremeria_fontana', name='Cremeria La Fontana', kind='GELATERIA · BAR', town='Farigliano',
      addr='Piazza Vittorio Emanuele II, 44 · Farigliano', tel='0173 76767',
      h1='Il gelato<br>della <i>piazza</i>.', lead='Gelato, caffè e una pausa in centro a Farigliano. Passa a trovarci in piazza.',
      cards=[('Gelato','I gusti del giorno, in coppetta o in cono.'),('Caffè & bar','Colazione, caffè e aperitivo in piazza.'),('Da asporto','Vaschette da portare a casa o in festa.')],
      nav=['Gelato','Bar','Dove siamo'], cta='Chiamaci',
      bg='#FFF4EC', ink='#3A1F2B', acc='#E36B7E', acc2='#F6C9A8', font='DM Serif Display', icon='cone'),
 dict(slug='pianbosco', name='Agriturismo Pianbosco', kind='AGRITURISMO', town='Farigliano',
      addr='Località Pianbosco, 32 · Farigliano (CN)', tel=None,
      h1='Cucina di casa,<br><i>tra le colline.</i>', lead='Un agriturismo nelle Langhe con terrazza all’aperto, piatti della tradizione e vini del territorio.',
      cards=[('La cucina','Piatti della tradizione piemontese.'),('La terrazza','Pranzi all’aperto con vista sulle colline.'),('I vini','Una carta con i vini della zona.')],
      nav=['Cucina','Terrazza','Dove siamo'], cta='Prenota un tavolo',
      bg='#F1EEE4', ink='#23301F', acc='#6B8E4E', acc2='#D9C9A3', font='DM Serif Display', icon='hills'),
 dict(slug='pizzelia', name="Pizz'Elia", kind='PIZZERIA', town='Fossano',
      addr='Via Matteotti, 10 · Fossano', tel='0172 243187',
      h1='Pizza a lievito<br><i>madre.</i>', lead='Impasto a lievitazione naturale, bordo croccante e ingredienti scelti. Anche pizza vegana e birre artigianali.',
      cards=[('Lievito madre','Un impasto leggero e croccante.'),('Anche vegana','Pizze vegetariane e vegane.'),('Birre artigianali','Da abbinare alla tua pizza.')],
      nav=['Le pizze','Birre','Dove siamo'], cta='Chiama per ordinare',
      bg='#FBF3E6', ink='#1E1A17', acc='#D7431F', acc2='#F2B33D', font='Anton', icon='pizza'),
 dict(slug='pizzoteca', name='La Pizzoteca', kind='PIZZERIA · FOSSANO', town='Fossano',
      addr='Via Giuseppe Verdi, 7 · Fossano', tel=None,
      h1='Una biblioteca<br>di <i>pizze.</i>', lead='Una pizzeria piccola e originale vicino alla stazione: tanti condimenti e diversi impasti tra cui scegliere. Anche da asporto.',
      cards=[('Tanti impasti','Scegli la base che preferisci.'),('Mille condimenti','Il “catalogo” delle nostre pizze.'),('Da asporto','Passa a ritirarla vicino alla stazione.')],
      nav=['Il catalogo','Impasti','Dove siamo'], cta='Ordina da asporto',
      bg='#F4EFE6', ink='#1D2A44', acc='#C8553D', acc2='#8FB3C9', font='DM Serif Display', icon='book'),
 dict(slug='numero8', name='Numero 8', kind='PARRUCCHIERE', town='Mondovì',
      addr='Via Botta, 8 · Mondovì', tel='339 569 0422',
      h1='Il tuo stile,<br><i>a Mondovì.</i>', lead='Taglio, colore e piega in centro a Mondovì. Prenota il tuo appuntamento con un messaggio.',
      cards=[('Taglio','Un taglio pensato per te.'),('Colore','Dal ritocco al cambio look.'),('Piega','Per tutti i giorni o le occasioni speciali.')],
      nav=['Servizi','Il salone','Dove siamo'], cta='Prenota su WhatsApp',
      bg='#F7F2EE', ink='#141414', acc='#B08D57', acc2='#E9DCCF', font='Anton', icon='eight'),
]
ICONS={
'cone':'<svg viewBox="0 0 200 260"><circle cx="70" cy="80" r="46" fill="{acc}"/><circle cx="130" cy="80" r="46" fill="{acc2}"/><circle cx="100" cy="45" r="44" fill="#fff"/><path d="M40 110 H160 L100 250 Z" fill="#D9A26B"/><path d="M60 130 L130 200 M90 115 L150 175 M140 130 L70 200 M110 115 L50 175" stroke="#B9824E" stroke-width="5"/></svg>',
'hills':'<svg viewBox="0 0 260 200"><circle cx="190" cy="55" r="30" fill="{acc2}"/><path d="M0 150 Q60 70 130 130 T260 110 V200 H0Z" fill="{acc}"/><path d="M0 175 Q80 120 160 165 T260 150 V200 H0Z" fill="{ink}"/><g stroke="{acc2}" stroke-width="3"><path d="M30 168 v-14 M50 160 v-14 M70 156 v-14 M90 158 v-14"/></g></svg>',
'pizza':'<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" fill="{acc2}"/><circle cx="100" cy="100" r="76" fill="{acc}"/><g fill="#FBF3E6"><circle cx="70" cy="75" r="14"/><circle cx="125" cy="68" r="12"/><circle cx="118" cy="125" r="16"/><circle cx="68" cy="125" r="10"/></g><g fill="#3E7B3A"><path d="M92 96 q12 -16 24 0 q-12 12 -24 0z"/><path d="M80 150 q12 -16 24 0 q-12 12 -24 0z"/></g></svg>',
'book':'<svg viewBox="0 0 240 200"><g><rect x="20" y="40" width="40" height="150" fill="{acc}"/><rect x="66" y="20" width="34" height="170" fill="{acc2}"/><rect x="106" y="55" width="44" height="135" fill="{ink}"/><rect x="156" y="30" width="30" height="160" fill="{acc}"/><rect x="190" y="70" width="34" height="120" fill="{acc2}" transform="rotate(8 207 130)"/></g><circle cx="128" cy="100" r="15" fill="{acc2}"/></svg>',
'eight':'<svg viewBox="0 0 200 240"><text x="100" y="205" text-anchor="middle" font-family="Anton" font-size="240" fill="{acc}">8</text><g transform="translate(130 20) rotate(25)" fill="none" stroke="{ink}" stroke-width="7"><circle cx="0" cy="60" r="13"/><circle cx="34" cy="60" r="13"/><path d="M6 49 L40 0 M28 49 L-6 0" stroke-linecap="round"/></g></svg>',
}
T='''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} – {town} (bozza)</title><link rel="stylesheet" href="../../../tools/fonts/fonts.css">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:{bg};color:{ink};font-family:'Space Grotesk',sans-serif}}
.wrap{{max-width:1300px;margin:0 auto;padding:0 56px}}
header{{display:flex;justify-content:space-between;align-items:center;height:84px;border-bottom:1px solid {ink}22}}
.logo{{font-family:'{font}';font-size:30px;line-height:1}} .logo small{{display:block;font-family:'Space Grotesk';font-size:10px;letter-spacing:.35em;font-weight:700;color:{acc};margin-top:5px}}
nav{{display:flex;gap:30px;font-weight:500;font-size:15px}}
.btn{{display:inline-block;background:{acc};color:#fff;padding:14px 26px;border-radius:999px;font-weight:700;font-size:15px;text-decoration:none}}
.btn.o{{background:transparent;color:{ink};border:1.5px solid {ink}}}
.hero{{display:grid;grid-template-columns:1.15fr 1fr;gap:40px;align-items:center;padding:70px 0 60px}}
.kick{{font-size:13px;letter-spacing:.32em;font-weight:700;color:{acc}}}
h1{{font-family:'{font}';font-weight:400;font-size:{h1size}px;line-height:.98;margin:20px 0 24px}}
h1 i{{font-family:'DM Serif Display';font-style:italic;color:{acc}}}
.lead{{font-size:20px;line-height:1.5;opacity:.78;max-width:520px}}
.ctas{{display:flex;gap:12px;margin-top:32px;flex-wrap:wrap}}
.art{{background:{acc2}55;border-radius:28px 220px 28px 28px;height:520px;display:flex;align-items:center;justify-content:center}}
.art svg{{width:68%;height:68%}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding:10px 0 60px}}
.card{{background:#fff;border-radius:18px;padding:28px;border:1px solid {ink}14}}
.card b{{font-family:'{font}';font-weight:400;font-size:28px;display:block;margin-bottom:8px}}
.card span{{opacity:.7;line-height:1.5}}
.where{{background:{ink};color:{bg};border-radius:24px;padding:40px;display:flex;justify-content:space-between;align-items:center;gap:20px;margin-bottom:60px;flex-wrap:wrap}}
.where h2{{font-family:'{font}';font-weight:400;font-size:40px}}
.wm{{position:fixed;right:18px;bottom:14px;font-size:12px;letter-spacing:.2em;font-weight:700;background:{ink};color:{bg};padding:6px 10px;border-radius:6px;opacity:.75}}
@media (max-width:700px){{
 .wrap{{padding:0 20px}} nav{{display:none}} header .btn{{display:none}}
 .hero{{grid-template-columns:1fr;padding:34px 0 30px;gap:26px}} h1{{font-size:{h1m}px}} .lead{{font-size:17px}}
 .art{{height:260px;order:-1;border-radius:22px 120px 22px 22px}}
 .cards{{grid-template-columns:1fr;gap:12px;padding-bottom:30px}} .card{{padding:20px}}
 .where{{padding:26px}} .where h2{{font-size:30px}}
}}
</style></head><body><div class="wrap">
<header><div class="logo">{name}<small>{kind}</small></div><nav>{nav}</nav><a class="btn" href="#">{cta}</a></header>
<section class="hero"><div><div class="kick">{townU}</div><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="ctas"><a class="btn" href="#">{cta} →</a><a class="btn o" href="#">Come arrivare</a></div></div>
<div class="art">{icon}</div></section>
<section class="cards">{cards}</section>
<section class="where"><div><div class="kick" style="color:{acc2}">DOVE SIAMO</div><h2>{addr}</h2>{telline}</div><a class="btn" href="#">Apri in Google Maps</a></section>
</div><div class="wm">BOZZA · RAISSGRAPHIQUE</div></body></html>'''
for b in B:
    d=os.path.join(os.path.dirname(__file__),b['slug']);os.makedirs(d,exist_ok=True)
    ic=ICONS[b['icon']].format(**b)
    anton=b['font']=='Anton'
    s=T.format(**{**b,'nav':''.join(f'<span>{n}</span>' for n in b['nav']),'townU':b['town'].upper(),
      'cards':''.join(f'<div class="card"><b>{t}</b><span>{x}</span></div>' for t,x in b['cards']),
      'icon':ic,'telline':(f'<p style="margin-top:10px;opacity:.8">Tel. {b["tel"]}</p>' if b['tel'] else ''),
      'h1size':104 if anton else 92,'h1m':62 if anton else 54})
    if anton: s=s.replace("h1{font-family:'Anton';font-weight:400;","h1{font-family:'Anton';font-weight:400;text-transform:uppercase;letter-spacing:.01em;")
    open(os.path.join(d,'index.html'),'w').write(s)
print('ok')
