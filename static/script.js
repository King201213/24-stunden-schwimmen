// Holt das Eingabefeld für die Personen-/Bahnenanzahl aus dem HTML.
const feld = document.getElementById("zahl");
// Holt das Element, in dem später ein Ergebnis angezeigt werden kann.
const ergebnis = document.getElementById("ergebnis");
function neueId() {
  if (window.crypto && crypto.randomUUID) {
    return crypto.randomUUID();
  }
  const zufall = new Uint8Array(16);
  crypto.getRandomValues(zufall);
  return Array.from(zufall, function (b) {
    return b.toString(16).padStart(2, "0");
  }).join("");
}

async function in_den_Localstorage() {  
  const anzahl_bahnen = 1;
  const id = neueId();
  localStorage.setItem(id , feld.value + "," + anzahl_bahnen); // Speichert die eingegebene Zahl im Local Storage unter einer eindeutigen ID
  await senden(); // Ruft die Funktion senden() auf, um die Daten an den Server zu senden
  feld.value = ""; // Leert das Eingabefeld nach dem Senden
}




async function senden() {
  const daten = {};
  for (let i = 0; i < localStorage.length; i++) {
    const schluessel = localStorage.key(i);
    daten[schluessel] = localStorage.getItem(schluessel) ;
  }
  
  
  console.log(daten); // Daten in der Konsole ausgeben
  
  
  const antwort = await fetch("/add_bahn", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
  },
    body: JSON.stringify(daten) // Daten als JSON-String senden
  });
  const antwort_server = await antwort.json();

  console.log(antwort_server); // Antwort vom Server in der Konsole ausgeben
  
  const schluessel = Object.keys(antwort_server);
  for (let i = 0; i < schluessel.length; i++) {
    localStorage.removeItem(schluessel[i]);
  }

}