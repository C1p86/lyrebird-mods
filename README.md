# lyrebird-mods

Catalogo delle mod per la versione di sviluppo di Lyrebird, un'app per esercitarsi a cantare. L'app lo legge da qui: **Impostazioni → Mod**.

Una mod è un piccolo script JavaScript che riceve le parole e le note del brano aperto e può spostarle. Non vede file, rete né altro dell'app.

## Fare una mod

Una cartella in `mods/`, con un nome in minuscolo (lettere, numeri e trattini) e due file.

`mod.json` la descrive:

| Campo | Contenuto |
|---|---|
| `name`, `summary`, `author`, `version` | Ciò che si legge nel catalogo |
| `api` | Versione delle funzioni richieste: `1`, oppure `2` per le statistiche di ascolto |
| `service` | Solo per le mod che accendono una funzione già nell'app: `download`, `lastfm` o `rocksky`. Lo script non viene eseguito |
| `icon` | Nome di un simbolo di SF Symbols, facoltativo |
| `options` | Regolazioni mostrate nell'app, anche nessuna (`[]`) |

Ogni regolazione ha `id`, `name`, `type` e `default`. Con `"type": "slider"` si aggiungono `min`, `max`, `step` e, volendo, `unit`. Con `"type": "toggle"` il `default` è `0` o `1`, e lo script riceve `false` o `true`.

`mod.js` definisce la funzione `edit`:

```js
function edit(song, options) {
  // song.lines: [{ text, isHeard, words: [{ text, time }] }]
  // song.notes: [{ start, end, pitch }]
  return song;
}
```

- I tempi sono in secondi dall'inizio del brano, `pitch` è la nota MIDI (60 è il Do centrale).
- `isHeard` è vero se i tempi della riga vengono dalla voce e non da una stima.
- Il numero di righe e di parole non può cambiare. Le note si possono anche aggiungere o togliere.
- I tempi vengono rimessi in ordine e dentro il brano.
- Una mod ha due secondi di tempo. Se sbaglia o ci mette di più l'app la salta e mostra l'errore.
- Le mod accese si applicano una dopo l'altra, nell'ordine in cui sono state installate.
- Serve un testo sincronizzato: senza, le mod non partono.

## Pubblicare

`index.json` non si scrive a mano: contiene l'impronta SHA-256 di ogni script, e l'app rifiuta quelli che non corrispondono.

```bash
python3 build.py
```

Poi commit e push su `main`. Nell'app basta ricaricare il catalogo.
