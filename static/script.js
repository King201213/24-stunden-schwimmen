const feld = document.getElementById("zahl");
const ergebnis = document.getElementById("ergebnis");
const SCHLUESSEL = "queue";





async function senden() {
  // Number() macht aus dem Text im Feld eine echte Zahl.
  // Ohne das würde Python "5" + 1 rechnen und einen Fehler melden.
  const nummer = Number(feld.value);
  const zahl_json = { "person": nummer };  // {"zahl":5}
  queue.push({
    id: crypto.randomUUID(),
    nummer: nummer
});
  localStorage.setItem(SCHLUESSEL, JSON.stringify(queue));

  const antwort = await fetch("/bahnen_hinzufügen", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(zahl_json),

  });


  const daten = await antwort.json();          // {"zahl":6}

  }


