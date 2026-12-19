from flask import Flask, render_template, request , jsonify
import sqlite3

verbindung = sqlite3.connect("datenbank.db")  # Verbindung zur Datenbank herstellen

app = Flask(__name__)

verbindung.execute('''CREATE TABLE IF NOT EXISTS bahnen(nummer INTEGER PRIMARY KEY, name TEXT , gruppe TEXT , bahnen INTEGER default 0)''')  # Tabelle erstellen, falls sie noch nicht existiert

nummern = [(n,) for n in range(1, 1000)]  # Liste von Nummern von 1 bis 999 erstellen
verbindung.executemany('INSERT OR IGNORE INTO bahnen(nummer) VALUES (?)', nummern)  # Nummern in die Tabelle einfügen, falls sie noch nicht existieren
verbindung.commit()  # Änderungen speichern
verbindung.close()  # Verbindung zur Datenbank schließen
@app.route("/")                               # die Startseite
def index():
    return render_template("index.html")     # die Webseite ausliefern


@app.post("/bahnen_hinzufügen")                        # hier kommt die Zahl an
def bahnen_hinzufügen():
    nummern = request.get_json() 
    verbindung = sqlite3.connect("datenbank.db")  # Verbindung zur Datenbank herstellen

    

    verbindung.commit()  # Änderungen speichern
    verbindung.close()  # Verbindung zur Datenbank schließen
    return nummern



if __name__ == '__main__':
    app.run(debug=True)