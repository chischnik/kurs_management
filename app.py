"""
Ostfalia Kurs-Manager - Flask Web Version mit Studentenverwaltung
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'ostfalia_secret_key_2024'

# Datenbank-Dateien
KURSE_FILE = 'kurse.json'
STUDENTEN_FILE = 'studenten.json'

def lade_kurse():
    """Lädt Kurse aus JSON-Datei"""
    try:
        if os.path.exists(KURSE_FILE):
            with open(KURSE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Fehler beim Laden der Kurse: {e}")
    
    # Fallback: Beispielkurse
    beispieldaten = [
        {"name": "Mathematik 1", "dozent": "Prof. Schmidt", "semester": 1, "credits": 5, "note": 2.0, "abgeschlossen": True},
        {"name": "Programmierung", "dozent": "Prof. Müller", "semester": 1, "credits": 5, "note": 1.7, "abgeschlossen": True},
        {"name": "Physik", "dozent": "Prof. Weber", "semester": 2, "credits": 5, "note": None, "abgeschlossen": False},
        {"name": "Datenbanken", "dozent": "Prof. Schneider", "semester": 2, "credits": 5, "note": 2.3, "abgeschlossen": True},
        {"name": "Web-Technologien", "dozent": "Prof. Fischer", "semester": 3, "credits": 5, "note": None, "abgeschlossen": False}
    ]
    speichere_kurse(beispieldaten)
    return beispieldaten

def speichere_kurse(kurse):
    """Speichert Kurse in JSON-Datei"""
    try:
        with open(KURSE_FILE, 'w', encoding='utf-8') as f:
            json.dump(kurse, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Fehler beim Speichern der Kurse: {e}")

def lade_studenten():
    """Lädt Studenten aus JSON-Datei"""
    try:
        if os.path.exists(STUDENTEN_FILE):
            with open(STUDENTEN_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Fehler beim Laden der Studenten: {e}")
    
    # Fallback: Beispieldaten für Studenten mit Adressen
    beispieldaten = [
        {
            "id": 1,
            "vorname": "Max",
            "nachname": "Mustermann",
            "geburtsdatum": "2000-05-15",
            "strasse": "Hauptstraße 123",
            "plz": "38300",
            "stadt": "Wolfenbüttel",
            "email": "max.mustermann@student.ostfalia.de",
            "telefon": "05331 123456",
            "kurse": [
                {"name": "Mathematik 1", "note": 2.0, "semester": 1, "credits": 5, "datum": "15.01.2024"},
                {"name": "Programmierung", "note": 1.7, "semester": 1, "credits": 5, "datum": "20.02.2024"}
            ],
            "gesamtnote": 1.85,
            "gesamt_credits": 10
        },
        {
            "id": 2,
            "vorname": "Anna",
            "nachname": "Schmidt",
            "geburtsdatum": "2001-03-22",
            "strasse": "Musterweg 45",
            "plz": "38302",
            "stadt": "Wolfenbüttel",
            "email": "anna.schmidt@student.ostfalia.de",
            "telefon": "05331 654321",
            "kurse": [
                {"name": "Mathematik 1", "note": 1.3, "semester": 1, "credits": 5, "datum": "18.01.2024"},
                {"name": "Programmierung", "note": 1.0, "semester": 1, "credits": 5, "datum": "22.02.2024"},
                {"name": "Datenbanken", "note": 2.3, "semester": 2, "credits": 5, "datum": "10.03.2024"}
            ],
            "gesamtnote": 1.53,
            "gesamt_credits": 15
        }
    ]
    speichere_studenten(beispieldaten)
    return beispieldaten

def speichere_studenten(studenten):
    """Speichert Studenten in JSON-Datei"""
    try:
        with open(STUDENTEN_FILE, 'w', encoding='utf-8') as f:
            json.dump(studenten, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Fehler beim Speichern der Studenten: {e}")

def berechne_durchschnittsnote(kurse):
    """Berechnet Durchschnittsnote aller abgeschlossenen Kurse"""
    abgeschlossene_kurse = [k for k in kurse if k.get('abgeschlossen') and k.get('note') is not None]
    if not abgeschlossene_kurse:
        return 0.0
    
    gesamt_note = sum(k['note'] * k['credits'] for k in abgeschlossene_kurse)
    gesamt_credits = sum(k['credits'] for k in abgeschlossene_kurse)
    
    return round(gesamt_note / gesamt_credits, 2) if gesamt_credits > 0 else 0.0

def berechne_gesamt_credits(kurse):
    """Berechnet Gesamt-ECTS aller abgeschlossenen Kurse"""
    return sum(k['credits'] for k in kurse if k.get('abgeschlossen'))

@app.route('/')
def index():
    kurse = lade_kurse()
    durchschnitt = berechne_durchschnittsnote(kurse)
    gesamt_credits = berechne_gesamt_credits(kurse)
    
    return render_template('index.html', 
                         kurse=kurse,
                         durchschnitt=durchschnitt,
                         gesamt_credits=gesamt_credits)

@app.route('/studenten')
def studenten():
    """Route für Studentenverwaltung"""
    studenten_liste = lade_studenten()
    kurse = lade_kurse()  # Kurse für das Template laden
    
    # Berechne beste Studenten
    studenten_mit_noten = [s for s in studenten_liste if s.get('gesamtnote') is not None]
    beste_studenten = sorted(studenten_mit_noten, key=lambda x: x['gesamtnote'])[:3]
    
    return render_template('studenten.html', 
                         studenten=studenten_liste,
                         beste_studenten=beste_studenten,
                         kurse=kurse)  # Kurse an Template übergeben

@app.route('/add_course', methods=['POST'])
def add_course():
    try:
        name = request.form['name']
        dozent = request.form['dozent']
        semester = int(request.form['semester'])
        credits = int(request.form['credits'])
        
        if not name or not dozent:
            flash('Kursname und Dozent müssen ausgefüllt sein', 'error')
        else:
            kurse = lade_kurse()
            neuer_kurs = {
                'name': name,
                'dozent': dozent,
                'semester': semester,
                'credits': credits,
                'note': None,
                'abgeschlossen': False
            }
            kurse.append(neuer_kurs)
            speichere_kurse(kurse)
            flash(f'Kurs "{name}" erfolgreich hinzugefügt', 'success')
            
    except ValueError:
        flash('Bitte gültige Zahlen für Semester und ECTS eingeben', 'error')
    except Exception as e:
        flash(f'Fehler: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/complete_course', methods=['POST'])
def complete_course():
    try:
        kurs_name = request.form['kurs_name']
        note = float(request.form['note'].replace(',', '.'))
        
        if 1.0 <= note <= 5.0:
            kurse = lade_kurse()
            kurs_gefunden = False
            
            for kurs in kurse:
                if kurs['name'] == kurs_name:
                    kurs['note'] = note
                    kurs['abgeschlossen'] = True
                    kurs_gefunden = True
                    break
            
            if kurs_gefunden:
                speichere_kurse(kurse)
                flash(f'Kurs "{kurs_name}" mit Note {note} abgeschlossen', 'success')
            else:
                flash(f'Kurs "{kurs_name}" nicht gefunden', 'error')
        else:
            flash('Note muss zwischen 1.0 und 5.0 liegen', 'error')
            
    except ValueError:
        flash('Bitte eine gültige Note eingeben', 'error')
    
    return redirect(url_for('index'))

@app.route('/delete_course/<kurs_name>')
def delete_course(kurs_name):
    kurse = lade_kurse()
    original_count = len(kurse)
    kurse = [k for k in kurse if k['name'] != kurs_name]
    
    if len(kurse) < original_count:
        speichere_kurse(kurse)
        flash(f'Kurs "{kurs_name}" gelöscht', 'success')
    else:
        flash(f'Kurs "{kurs_name}" nicht gefunden', 'error')
    
    return redirect(url_for('index'))

# STUDENTEN-ROUTEN

@app.route('/add_student', methods=['POST'])
def add_student():
    try:
        vorname = request.form['vorname']
        nachname = request.form['nachname']
        geburtsdatum = request.form['geburtsdatum']
        strasse = request.form['strasse']
        plz = request.form['plz']
        stadt = request.form['stadt']
        email = request.form['email']
        telefon = request.form['telefon']
        
        if not vorname or not nachname or not geburtsdatum:
            flash('Vorname, Nachname und Geburtsdatum müssen ausgefüllt sein', 'error')
        else:
            studenten = lade_studenten()
            student_id = len(studenten) + 1
            neuer_student = {
                'id': student_id,
                'vorname': vorname,
                'nachname': nachname,
                'geburtsdatum': geburtsdatum,
                'strasse': strasse,
                'plz': plz,
                'stadt': stadt,
                'email': email,
                'telefon': telefon,
                'kurse': [],
                'gesamtnote': None,
                'gesamt_credits': 0
            }
            studenten.append(neuer_student)
            speichere_studenten(studenten)
            flash(f'Student "{vorname} {nachname}" erfolgreich hinzugefügt', 'success')
            
    except Exception as e:
        flash(f'Fehler: {str(e)}', 'error')
    
    return redirect(url_for('studenten'))

@app.route('/add_student_kurs', methods=['POST'])
def add_student_kurs():
    try:
        student_id = int(request.form['student_id'])
        kurs_name = request.form['kurs_name']
        note = float(request.form['note'].replace(',', '.'))
        semester = int(request.form['semester'])
        credits = int(request.form['credits'])
        
        if 1.0 <= note <= 5.0:
            studenten = lade_studenten()
            student_gefunden = False
            
            for student in studenten:
                if student['id'] == student_id:
                    neuer_kurs = {
                        'name': kurs_name,
                        'note': note,
                        'semester': semester,
                        'credits': credits,
                        'datum': datetime.now().strftime("%d.%m.%Y")
                    }
                    student['kurse'].append(neuer_kurs)
                    
                    # Aktualisiere Gesamtstatistiken
                    if student['kurse']:
                        gesamt_note = sum(k['note'] * k['credits'] for k in student['kurse'])
                        gesamt_credits = sum(k['credits'] for k in student['kurse'])
                        
                        if gesamt_credits > 0:
                            student['gesamtnote'] = round(gesamt_note / gesamt_credits, 2)
                        student['gesamt_credits'] = gesamt_credits
                    
                    student_gefunden = True
                    break
            
            if student_gefunden:
                speichere_studenten(studenten)
                flash(f'Kurs "{kurs_name}" für Student hinzugefügt', 'success')
            else:
                flash(f'Student mit ID "{student_id}" nicht gefunden', 'error')
        else:
            flash('Note muss zwischen 1.0 und 5.0 liegen', 'error')
            
    except ValueError:
        flash('Bitte gültige Zahlen eingeben', 'error')
    except Exception as e:
        flash(f'Fehler: {str(e)}', 'error')
    
    return redirect(url_for('studenten'))

@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):
    studenten = lade_studenten()
    original_count = len(studenten)
    studenten = [s for s in studenten if s['id'] != student_id]
    
    if len(studenten) < original_count:
        speichere_studenten(studenten)
        flash('Student erfolgreich gelöscht', 'success')
    else:
        flash('Student nicht gefunden', 'error')
    
    return redirect(url_for('studenten'))

if __name__ == '__main__':
    # Stelle sicher, dass Datenbank-Dateien mit Beispieldaten existieren
    if not os.path.exists(KURSE_FILE):
        kurse = lade_kurse()  # Dies lädt die Beispieldaten
    
    if not os.path.exists(STUDENTEN_FILE):
        studenten = lade_studenten()  # Dies lädt die Beispieldaten
    
    app.run(debug=True, host='0.0.0.0', port=5000)