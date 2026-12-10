# musica.diasio.ch: memoria di progetto

Ultimo aggiornamento: 2 dicembre 2026 (Venerdì Nero nella sala d’ascolto, promo «fuori ora», «Chi è» con Replica e Libera Uscita); creazione del sito: 3 novembre 2026.

## Cos'è
Pagina artista di **D.IAsio** (rap conscious dal Ticino; stesso autore dei romanzi firmati «D. Iasio» su libri.diasio.ch). Repo pubblico `krastaman85/musica-diasio-ch`, GitHub Pages con `CNAME` = `musica.diasio.ch`. Il DNS su Hostpoint deve avere il record CNAME `musica` → `krastaman85.github.io` (come `libri`).

## Regole dell'utente
- Italiano, risposte operative; distinguere dati e inferenze; dire cosa fa l'utente e cosa fa Claude.
- **Mai nominare lo strumento musicale usato** (né nei testi del sito né nei metadati). Dicitura fissa nel piè di pagina: «Testi di D.IAsio. Musica e immagini create con l’ausilio di strumenti IA.»
- Il merge o il push su `main` pubblica. Nessun token o Secret nei file.
- Testi dei brani: solo quelli approvati (da `righe.json` dei sorgenti del video karaoke in Drive, `Audio e Video D. Iasio/1 Musica con licenza/Singoli/<brano>/05 - Video/<brano> - sorgenti video.zip`). Non inventare versi.

## Struttura
- `index.html` è generato: `python3 tools/build.py` (modello `tools/modello.html`, dati `tools/brani.py`, `tools/dati/*-righe.json` e `*-colpi.json`). Dopo modifiche a css/js aggiornare `VERSIONE` in `tools/build.py` e rilanciare (aggiorna anche privacy e 404).
- `js/site.js`: YouTube IFrame API caricata solo al clic (host `youtube-nocookie.com`), testo sincronizzato parola per parola, mappa del brano (energia a 10 valori al secondo), effetti su canvas (schegge per Spirale, braci per Archivio), barra d'ascolto, link ai versi `?t=SECONDI#slug`, GoatCounter (`diasio`, percorsi con il dominio davanti; eventi `musica/play/<id>` e `musica/condividi/<id>`). `?debug=1` espone `window.__diasio`.
- Brani: `archivio` (L'Archivio della Sete, YouTube `AfqDMkfEWsQ`, 3:56), `spirale` (Spirale di vetro, `GMXOeERJDZ0`, 5:21) e `venerdi` (Venerdì Nero, `93KyT6T50sA`, 4:27; dati da `video-tools\lavori\Quinta Muraria\VN_ufficiale\righe.json` e `colpi.json`, poster dalla grafica «sito - venerdi-nero hero»; effetto: pacchi che cadono). I video 16:9 partono con l'audio a 0 s (durate verificate con ffprobe), quindi nessuno scarto tra video e testo.
- Prova reale del 3/11 in Chrome sul PC: play da un verso, testo in sincrono con il karaoke del video, barra d'ascolto ok. In cloud YouTube non parte (Chromium senza accesso): provare sul PC con `python -m http.server` nella copia `C:\Users\krast\OneDrive\Documenti\GitHub\musica-diasio-ch`.
- Immagini: scene dei videoclip (Firefly) ridotte in `img/`; logo `img/diasio-logo.svg` dal pacchetto «D.IAsio-logo» (Drive, cartella di Spirale di vetro). Font locali, licenza SIL OFL.

## Struttura della pagina (2/12/2026)
Hero → promo **Venerdì Nero** «fuori ora» (`#nuovo`, niente più conto alla rovescia; pulsanti «Ascolta con il testo» → `#venerdi-nero` e YouTube; loop muto `img/venerdi-nero-loop.mp4`) → album **Quinta Muraria** (`#quinta-muraria`, uscita 2027 senza data; brani con `"sezione": "qm"`: Spirale di vetro e Venerdì Nero, scheda `#venerdi-nero`) → **Singoli** (`#singoli`: L'Archivio della Sete) → «Chi è» → romanzi → canali (YouTube, Instagram, TikTok @d.diasio).
- Spirale di vetro negli store dal 29.01.2027 (Amuse, ISRC SE62M2613356): pulsante «Pre-save» nella scheda del brano (campo `presave` in `tools/brani.py`, link https://share.amuse.io/track/d-iasio-spirale-di-vetro, 10.12.2026); album Quinta Muraria il 26.03.2027 (kicker della sezione). Dopo il 29.01 sostituire il pre-save con i link agli store.
- Le uscite di Venerdì Nero negli store sono previste nel 2027: non scrivere «su Spotify» finché non c'è il link.
- «Chi è» (decisione di Davide del 2/12/2026): non citare CASEBACK né La Tirannia del Merito; lavori in corso citati: solo **Replica** (seguito di Quinta Muraria, lo schermo al posto del muro) e **Libera Uscita** (EP sul fine vita in Svizzera); gli altri progetti restano in sospeso e non vanno annunciati.
- Non mostrare numeri di traccia, «atti» numerati né la scaletta dell'album finché non è definitiva; per i brani usciti si scrive «primo/secondo estratto».

## Negozio (07.12.2026)
- Negozio Fourthwall: https://d-iasio-shop.fourthwall.com/ (stile coordinato: oro e nero del teatro, Cinzel, Cormorant, IBM Plex; CSS nel codice di intestazione di Fourthwall). Sul sito: voce «Negozio» nel menu e nel piè di pagina, blocco «Il botteghino» nella sezione dell'album con il download di Spirale di vetro. Album in download dal 26.03.2027: aggiungere allora il pulsante dell'album (https://d-iasio-shop.fourthwall.com/products/quinta-muraria-album-in-download-flac-mp3).
