// Sposta tutte le parole dello stesso tempo. Negativo: prima.
function edit(song, options) {
  for (const line of song.lines) {
    for (const word of line.words) word.time += options.shift;
  }
  return song;
}
