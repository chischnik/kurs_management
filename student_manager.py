import pandas as pd
import os
from datetime import datetime

class StudentManager:
    def __init__(self, excel_file='studenten.xlsx'):
        self.excel_file = excel_file
        self.studenten = []
        self.lade_studenten()
    
    def lade_studenten(self):
        """Lädt Studenten aus Excel-Datei"""
        if os.path.exists(self.excel_file):
            try:
                df = pd.read_excel(self.excel_file)
                self.studenten = df.to_dict('records')
            except Exception as e:
                print(f"Fehler beim Laden: {e}")
                self.studenten = []
        else:
            self.studenten = []
    
    def speichere_studenten(self):
        """Speichert Studenten in Excel-Datei"""
        if self.studenten:
            df = pd.DataFrame(self.studenten)
            df.to_excel(self.excel_file, index=False)
    
    def student_hinzufuegen(self, vorname, nachname, geburtsdatum):
        """Fügt neuen Studenten hinzu"""
        student_id = len(self.studenten) + 1
        student = {
            'id': student_id,
            'vorname': vorname,
            'nachname': nachname,
            'geburtsdatum': geburtsdatum,
            'kurse': [],
            'gesamtnote': None,
            'gesamt_credits': 0
        }
        self.studenten.append(student)
        self.speichere_studenten()
        return student
    
    def finde_student(self, student_id):
        """Findet Student by ID"""
        try:
            student_id = int(student_id)
            for student in self.studenten:
                if student['id'] == student_id:
                    return student
        except ValueError:
            pass
        return None
    
    def kurs_fuer_student_hinzufuegen(self, student_id, kurs_name, note, semester, credits):
        """Fügt Kurs für Studenten hinzu"""
        student = self.finde_student(student_id)
        if student:
            kurs = {
                'name': kurs_name,
                'note': note,
                'semester': semester,
                'credits': credits,
                'datum': datetime.now().strftime("%d.%m.%Y")
            }
            student['kurse'].append(kurs)
            
            # Aktualisiere Gesamtstatistiken
            self.aktualisiere_student_statistiken(student)
            self.speichere_studenten()
            return True
        return False
    
    def aktualisiere_student_statistiken(self, student):
        """Aktualisiert Note und Credits für Student"""
        if student['kurse']:
            gesamt_note = sum(kurs['note'] * kurs['credits'] for kurs in student['kurse'])
            gesamt_credits = sum(kurs['credits'] for kurs in student['kurse'])
            
            if gesamt_credits > 0:
                student['gesamtnote'] = round(gesamt_note / gesamt_credits, 2)
            student['gesamt_credits'] = gesamt_credits
    
    def beste_studenten(self, anzahl=3):
        """Gibt die besten Studenten zurück"""
        studenten_mit_noten = [s for s in self.studenten if s['gesamtnote'] is not None]
        return sorted(studenten_mit_noten, key=lambda x: x['gesamtnote'])[:anzahl]
    
    def loesche_student(self, student_id):
        """Löscht Student"""
        student = self.finde_student(student_id)
        if student:
            self.studenten.remove(student)
            self.speichere_studenten()
            return True
        return False