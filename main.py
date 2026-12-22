from flask import Flask, render_template, request , jsonify
import sqlite3
import socket

verbindung_datenbank = sqlite3.connect("datenbank.db")  # Verbindung zur Datenbank herstellen
verbindung_schluessel = sqlite3.connect("schluessel.db")  # Verbindung zur Schlüssel-Datenbank herstellen
app = Flask(__name__)

verbindung_datenbank.execute('''CREATE TABLE IF NOT EXISTS bahnen(nummer INTEGER PRIMARY KEY, name TEXT , gruppe TEXT , bahnen INTEGER default 0)''')  # Tabelle erstellen, falls sie noch nicht existiert
verbindung_schluessel.execute('''CREATE TABLE IF NOT EXISTS schluessel(schluessel TEXT PRIMARY KEY)''')  # Tabelle erstellen, falls sie noch nicht existiert

verbindung_datenbank.commit()  # Änderungen speichern
verbindung_schluessel.commit()  # Änderungen speichern
verbindung_datenbank.close()  # Verbindung zur Datenbank schließen
verbindung_schluessel.close()  # Verbindung zur Schlüssel-Datenbank schließen
@app.route("/")                               # die Startseite
def index():
    return render_template("index.html")     # die Webseite ausliefern

@app.post("/add_bahn")                          # die Route für das Hinzufügen einer Bahn
def add_bahn():
    verbindung_datenbank = sqlite3.connect("datenbank.db")  # Verbindung zur Datenbank herstellen
    verbindung_schluessel = sqlite3.connect("schluessel.db")  # Verbindung zur Schlüssel-Datenbank herstellen
    daten = request.get_json()  # JSON-Daten aus der Anfrage abrufen
    print(daten)
    schluessel_liste = list(daten.keys())  # Den Schlüssel aus den Daten extrahieren


    for schluessel in schluessel_liste:
        
        person = daten[schluessel].split(",")[0]  # Die Personendaten für den Schlüssel abrufen
        anzahl_bahnen = int(daten[schluessel].split(",")[1])
            
        schluessel_suchen = verbindung_schluessel.execute("SELECT schluessel FROM schluessel WHERE schluessel = ?", (schluessel,)).fetchone()  # Den Schlüssel in der Datenbank suchen
        if schluessel_suchen == None:  # Wenn der Schlüssel nicht gefunden wurde
            verbindung_datenbank.execute("UPDATE bahnen SET bahnen = bahnen + ? WHERE nummer = ?", (anzahl_bahnen, person))  # Die Anzahl der Bahnen für die entsprechende Nummer erhöhen
        verbindung_schluessel.execute("INSERT OR IGNORE INTO schluessel (schluessel) VALUES (?)", (schluessel,))  # Schlüssel in die Datenbank einfügen, falls er noch nicht existiert
    
    verbindung_datenbank.commit()
    verbindung_schluessel.commit()
    verbindung_datenbank.close()
    verbindung_schluessel.close()
    return jsonify(daten)  # Erfolgsnachricht zurückgeben
 




def lokale_ip_anzeigen():
    verbindung = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Es wird keine echte Verbindung hergestellt.
        verbindung.connect(("8.8.8.8", 80))
        print("IP-Adresse:", verbindung.getsockname()[0])
    finally:
        verbindung.close()

lokale_ip_anzeigen()



if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)