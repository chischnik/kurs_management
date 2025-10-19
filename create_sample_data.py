"""
Erstellt Beispieldaten für das Projekt inklusive Studenten
"""

import pandas as pd
import os
from student_manager import StudentManager

def create_sample_data():
    # Datenordner erstellen
    os.makedirs('data', exist_ok=True)
    
    # Studentenmanager erstellen
    student_manager = StudentManager()
    
    # Beispieldaten für Studenten
    studenten_daten = [
        {"vorname": "Kassie", "nachname": "Willson", "geburtsdatum": "13.10.1995"},
        {"vorname": "Jack", "nachname": "De la maison", "geburtsdatum": "04.12.1993"},
        {"vorname": "Bastian", "nachname": "Lingrad", "geburtsdatum": "02.02.2003"},
        {"vorname": "Silvie", "nachname": "de la fuente", "geburtsdatum": "23.04.2005"},
        {"vorname": "Delor", "nachname": "Mpassi", "geburtsdatum": "01.01.1992"}
    ]
    
    # Beispielkurse für Studenten (bis 3. Semester)
    kurse_daten = [
        # Kassie Willson
        {"student": "Kassie Willson", "kurse": [
            {"name": "Mathematik 1", "note": 2.3, "semester": 1, "credits": 6},
            {"name": "Programmierung 1", "note": 1.7, "semester": 1, "credits": 5},
            {"name": "Datenbanken", "note": 2.0, "semester": 2, "credits": 4},
            {"name": "Webentwicklung", "note": 1.3, "semester": 3, "credits": 5}
        ]},
        # Jack De la maison
        {"student": "Jack De la maison", "kurse": [
            {"name": "Mathematik 1", "note": 3.0, "semester": 1, "credits": 6},
            {"name": "Physik", "note": 2.7, "semester": 2, "credits": 5},
            {"name": "Algorithmen", "note": 2.0, "semester": 3, "credits": 6}
        ]},
        # Bastian Lingrad
        {"student": "Bastian Lingrad", "kurse": [
            {"name": "Programmierung 1", "note": 1.0, "semester": 1, "credits": 5},
            {"name": "Betriebssysteme", "note": 1.7, "semester": 2, "credits": 4},
            {"name": "Rechnernetze", "note": 2.3, "semester": 3, "credits": 5}
        ]},
        # Silvie de la fuente
        {"student": "Silvie de la fuente", "kurse": [
            {"name": "Mathematik 1", "note": 2.0, "semester": 1, "credits": 6},
            {"name": "Datenbanken", "note": 1.3, "semester": 2, "credits": 4}
        ]},
        # Delor Mpassi
        {"student": "Delor Mpassi", "kurse": [
            {"name": "Webentwicklung", "note": 1.7, "semester": 1, "credits": 5},
            {"name": "Software Engineering", "note": 2.0, "semester": 2, "credits": 6},
            {"name": "Projektmanagement", "note": 2.3, "semester": 3, "credits": 4}
        ]}
    ]
    
    # Studenten hinzufügen
    for student_daten in studenten_daten:
        student_manager.student_hinzufuegen(
            student_daten["vorname"],
            student_daten["nachname"], 
            student_daten["geburtsdatum"]
        )
    
    # Kurse für Studenten hinzufügen
    for student_kurse in kurse_daten:
        student = student_manager.finde_student_nach_name(
            student_kurse["student"].split(" ")[0],
            student_kurse["student"].split(" ")[1]
        )
        
        if student:
            for kurs in student_kurse["kurse"]:
                student.kurs_hinzufuegen(
                    kurs["name"],
                    kurs["note"], 
                    kurs["semester"],
                    kurs["credits"]
                )
    
    # Daten speichern
    student_manager.speichere_in_excel()
    
    print("Beispieldaten für 5 Studenten erstellt:")
    for student in student_manager.studenten:
        print(f"   - {student.vorname} {student.nachname} ({student.student_id})")
        print(f"     Kurse: {len(student.kurse)}, Durchschnitt: {student.durchschnittsnote_berechnen()}")
    
    # Statistik anzeigen
    student_manager.erstelle_statistik_bericht()

if __name__ == "__main__":
    create_sample_data()