const feld = document.getElementById("zahl");
const ergebnis = document.getElementById("ergebnis");




const bahnen = {}

for (let i = 1; i <= 999; i++) {
  bahnen[i] = 0;
}

async function senden() {
  // Number() macht aus dem Text im Feld eine echte Zahl.
  // Ohne das würde Python "5" + 1 rechnen und einen Fehler melden.
  const zahl = Number(feld.value);

  const antwort = await fetch("/rechnen", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(bahnen)

  });

  const daten = await antwort.json();          // {"zahl":6}
  ergebnis.textContent = "Ergebnis: " + daten[feld.value];
}

document.getElementById("senden").addEventListener("click", senden);