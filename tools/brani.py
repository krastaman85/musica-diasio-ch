# Dati dei brani di musica.diasio.ch (letti da tools/build.py).
# Testi e tempi: righe.json dei sorgenti del video karaoke (testo approvato, tempo di ogni parola).
# Energia e colpi: colpi.json (misurati sul FLAC). Il video YouTube parte con l'audio a 0 s: OFFSET = 0.

BRANI = [
    {
        "id": "archivio",
        "slug": "larchivio-della-sete",
        "yt": "AfqDMkfEWsQ",
        "titolo": "L’Archivio della Sete",
        "lato": "Singolo · fuori dagli album",
        "sezione": "singoli",
        "etichetta": "Singolo · 2026",
        "genere": "Conscious hip hop · boom bap",
        "durata": 236.04,
        "anno": "2026",
        "poster": "img/poster-archivio.webp",
        "fondo": "img/fondo-archivio.webp",
        "concept": (
            "Una società che ha sete di tutto: di consumo, di successo, di storie da vendere. "
            "Socrate alla cassa di un discount, la biblioteca di Alessandria che brucia in ogni feed, "
            "un vincente che conta i propri attacchi di panico come un perito contabile. "
            "E la domanda più scomoda: chi racconta il dolore degli altri lo salva o lo vende?"
        ),
        "righe": "archivio-righe.json",
        "colpi": "archivio-colpi.json",
        "sezioni": [
            (0, "Intro", "Crepitio del vinile, pianoforte scordato, archi."),
            (10.1, "Strofa 1", ""),
            (43.5, "Ritornello", ""),
            (76.8, "Strofa 2", ""),
            (109.6, "Ritornello", ""),
            (141.9, "Strofa 3", "Un taglio di silenzio, poi la voce di un ragazzo, come un vocale."),
            (154.1, "Strofa 4", ""),
            (176.5, "Ritornello", ""),
            (209.4, "Outro", ""),
            (219.6, "Finale", "Il battito sfuma con il pianoforte."),
        ],
        "voci": [("rap", "rap"), ("coro", "ritornello"), ("falsetto", "falsetto"), ("ragazzo", "la voce del ragazzo"), ("outro", "parlato")],
    },
    {
        "id": "spirale",
        "slug": "spirale-di-vetro",
        "yt": "GMXOeERJDZ0",
        "titolo": "Spirale di vetro",
        "lato": "Quinta Muraria · primo estratto",
        "sezione": "qm",
        "etichetta": "Dall’album Quinta Muraria",
        "isrc": "SE62M2613356",
        "presave": "https://share.amuse.io/track/d-iasio-spirale-di-vetro",  # negli store dal 29.01.2027 (Amuse, 10.12.2026)
        "presave_testo": "Pre-save · negli store dal 29 gennaio",
        "genere": "Progressive metal · jazz rap",
        "durata": 321.37,
        "anno": "2026",
        "poster": "img/poster-spirale.webp",
        "fondo": "img/fondo-spirale.webp",
        "concept": (
            "Un uomo di vetro scende una spirale senza fondo. La ragione scivola, l’ego si gonfia, "
            "lo specchio si rompe: rap serrato su un beat jazz, poi l’abisso in scream e growl, "
            "un flamenco sussurrato, la risalita in falsetto. Alla fine resta un respiro sul vetro."
        ),
        "righe": "spirale-righe.json",
        "colpi": "spirale-colpi.json",
        "sezioni": [
            (0, "Intro", "Violoncello solo, una nota lunga e funebre. Poi il beat jazz e il basso a sette corde."),
            (94.0, "Strofa 1", ""),
            (116.5, "Pre-ritornello", ""),
            (124.2, "Esplosione", "Riff death metal, blast beat, un violino neoclassico sopra il caos."),
            (140.4, "Ritornello", ""),
            (162.8, "Flamenco", "Silenzio. Poi una chitarra flamenca nervosa e il violino."),
            (178.1, "Strofa 2", ""),
            (193.2, "Crescendo", "Chitarre lente, violoncello e viola: un muro sinfonico."),
            (208.1, "Strofa 3", ""),
            (231.1, "Breakdown", "Dissonanza totale, in sette ottavi."),
            (254.9, "Ponte", ""),
            (285.8, "Outro", "Basso fretless, violino, poi un respiro che si spezza."),
        ],
        "voci": [("rap", "rap"), ("scream", "scream"), ("growl", "growl"), ("sussurro", "sussurro"), ("pulita", "voce pulita"), ("falsetto", "falsetto")],
    },
    {
        "id": "venerdi",
        "slug": "venerdi-nero",
        "yt": "93KyT6T50sA",
        "titolo": "Venerdì Nero",
        "lato": "Quinta Muraria · secondo estratto",
        "sezione": "qm",
        "etichetta": "Dall’album Quinta Muraria",
        "genere": "Black metal sinfonico · rap",
        "durata": 266.87,
        "anno": "2026",
        "poster": "img/poster-venerdi-nero.webp",
        "fondo": "img/fondo-venerdi-nero.webp",
        "concept": (
            "Il giorno in cui tutto è in offerta, tranne il tempo. Un uomo di vetro si riempie di pacchi "
            "fino a nascondere il cuore, mentre dietro ogni carrello corrono furgoni, magazzini senza sole "
            "e mani senza nome. Poi, su «Basta così», li lascia andare: torna la luce, e l’eclissi del valore sbiadisce."
        ),
        "righe": "venerdi-righe.json",
        "colpi": "venerdi-colpi.json",
        "sezioni": [
            (0, "Intro", "Un coro in latino, poi il conto alla rovescia."),
            (16.7, "Apertura", ""),
            (33.2, "Strofa 1", ""),
            (51.8, "Pre-ritornello", ""),
            (60.1, "Ritornello", ""),
            (80.8, "Timbri", ""),
            (88.7, "Strofa 2", ""),
            (110.9, "Pre-ritornello", ""),
            (119.1, "Ritornello", ""),
            (139.6, "Ponte", ""),
            (172.6, "La domanda", ""),
            (180.3, "Ritornello", ""),
            (205.3, "Timbri", ""),
            (208.5, "Basta così", ""),
            (238.4, "Finale", ""),
        ],
        "voci": [("rap", "rap"), ("coro", "ritornello"), ("pre", "voce pulita"), ("latino", "coro in latino"),
                 ("timbro", "timbri"), ("urlo", "urlo"), ("basta", "«Basta così»"), ("sussurro", "sussurro"), ("conta", "conto alla rovescia")],
    },
]
