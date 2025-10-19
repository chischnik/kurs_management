import pandas as pd
import os

class CourseManager:
    def __init__(self, excel_file='kurse.xlsx'):
        self.excel_file = excel_file
        self.kurse = []
        self.lade_kurse()
    
    def lade_kurse(self):
        """Lädt Kurse aus Excel-Datei"""
        if os.path.exists(self.excel_file):
            try:
                df = pd.read_excel(self.excel_file)
                self.kurse = df.to_dict('records')
            except Exception as e:
                print(f"Fehler beim Laden: {e}")
                self.kurse = []
        else:
            # Beispielkurse
            self.kurse = [
                {'name': 'Mathematik 1', 'dozent': 'Prof. Schmidt', 'semester': 1, 'credits': 5, 'note': 2.0, 'abgeschlossen': True},
                {'name': 'Programmierung', 'dozent': 'Prof. Müller', 'semester': 1, 'credits': 5, 'note': 1.7, 'abgeschlossen': True},
                {'name': 'Physik', 'dozent': 'Prof. Weber', 'semester': 2, 'credits': 5, 'note': None, 'abgeschlossen': False}
            ]
            self.speichere_in_excel()
    
    def speichere_in_excel(self):
        """Speichert Kurse in Excel-Datei"""
        if self.kurse:
            df = pd.DataFrame(self.kurse)
            df.to_excel(self.excel_file, index=False)
    
    def fuege_kurs_hinzu(self, name, dozent, semester, credits):
        """Fügt neuen Kurs hinzu"""
        kurs = {
            'name': name,
            'dozent': dozent,
            'semester': semester,
            'credits': credits,
            'note': None,
            'abgeschlossen': False
        }
        self.kurse.append(kurs)
        self.speichere_in_excel()
    
    def kurs_absolvieren(self, kurs_name, note):
        """Markiert Kurs als abgeschlossen mit Note"""
        for kurs in self.kurse:
            if kurs['name'] == kurs_name:
                kurs['note'] = note
                kurs['abgeschlossen'] = True
                self.speichere_in_excel()
                return True
        return False
    
    def berechne_durchschnittsnote(self):
        """Berechnet Durchschnittsnote aller abgeschlossenen Kurse"""
        abgeschlossene_kurse = [k for k in self.kurse if k['abgeschlossen'] and k['note'] is not None]
        if not abgeschlossene_kurse:
            return 0.0
        
        gesamt_note = sum(k['note'] * k['credits'] for k in abgeschlossene_kurse)
        gesamt_credits = sum(k['credits'] for k in abgeschlossene_kurse)
        
        return round(gesamt_note / gesamt_credits, 2) if gesamt_credits > 0 else 0.0
    
    def berechne_gesamt_credits(self):
        """Berechnet Gesamt-ECTS aller abgeschlossenen Kurse"""
        return sum(k['credits'] for k in self.kurse if k['abgeschlossen'])