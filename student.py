"""
Ostfalia Kurs-Manager - Student Modul
Definiert die Student-Klasse zur Verwaltung von Studentendaten.
"""

from datetime import datetime

class Student:
    """
    Eine Klasse, die einen Studenten an der Ostfalia repräsentiert.
    """
    
    def __init__(self, vorname, nachname, geburtsdatum, student_id=None):
        """
        Initialisiert ein Student-Objekt.
        
        Args:
            vorname (str): Vorname des Studenten
            nachname (str): Nachname des Studenten  
            geburtsdatum (str): Geburtsdatum im Format TT.MM.JJJJ
            student_id (str, optional): Studenten-ID. Defaults to None.
        """
        self.vorname = vorname
        self.nachname = nachname
        self.geburtsdatum = geburtsdatum
        self.student_id = student_id or self.generate_student_id()
        self.kurse = []  # Liste von belegten Kursen mit Noten
        self.immatrikulations_datum = datetime.now().strftime('%d.%m.%Y')
    
    def generate_student_id(self):
        """Generiert eine automatische Studenten-ID."""
        import random
        return f"OS{random.randint(10000, 99999)}"
    
    def alter_berechnen(self):
        """Berechnet das Alter des Studenten."""
        try:
            geburt = datetime.strptime(self.geburtsdatum, '%d.%m.%Y')
            heute = datetime.now()
            alter = heute.year - geburt.year - ((heute.month, heute.day) < (geburt.month, geburt.day))
            return alter
        except ValueError:
            return "Ungültiges Datum"
    
    def kurs_hinzufuegen(self, kurs_name, note, semester, credits):
        """
        Fügt einen abgeschlossenen Kurs hinzu.
        
        Args:
            kurs_name (str): Name des Kurses
            note (float): Note (1.0-5.0)
            semester (int): Semester
            credits (int): ECTS Punkte
        """
        kurs_data = {
            'kurs_name': kurs_name,
            'note': note,
            'semester': semester,
            'credits': credits,
            'abgeschlossen_am': datetime.now().strftime('%d.%m.%Y')
        }
        self.kurse.append(kurs_data)
    
    def durchschnittsnote_berechnen(self):
        """Berechnet die Durchschnittsnote aller Kurse."""
        if not self.kurse:
            return 0.0
        
        summe_noten = sum(kurs['note'] for kurs in self.kurse)
        return round(summe_noten / len(self.kurse), 2)
    
    def gesamt_ects_berechnen(self):
        """Berechnet die Gesamt-ECTS Punkte."""
        return sum(kurs['credits'] for kurs in self.kurse)
    
    def bestandene_kurse_anzahl(self):
        """Zählt die Anzahl der bestandenen Kurse (Note <= 4.0)."""
        return len([k for k in self.kurse if k['note'] <= 4.0])
    
    def kurse_nach_semester(self, max_semester=3):
        """Gibt Kurse bis zum angegebenen Semester zurück."""
        return [k for k in self.kurse if k['semester'] <= max_semester]
    
    def to_dict(self):
        """Konvertiert Student in Dictionary für Excel-Export."""
        return {
            'Studenten-ID': self.student_id,
            'Vorname': self.vorname,
            'Nachname': self.nachname,
            'Geburtsdatum': self.geburtsdatum,
            'Alter': self.alter_berechnen(),
            'Immatrikulationsdatum': self.immatrikulations_datum,
            'Anzahl Kurse': len(self.kurse),
            'Durchschnittsnote': self.durchschnittsnote_berechnen(),
            'Gesamt-ECTS': self.gesamt_ects_berechnen(),
            'Bestandene Kurse': self.bestandene_kurse_anzahl()
        }
    
    def kurse_to_dict(self):
        """Konvertiert alle Kurse für separate Excel-Tabelle."""
        kurse_liste = []
        for kurs in self.kurse:
            kurse_liste.append({
                'Studenten-ID': self.student_id,
                'Student': f"{self.vorname} {self.nachname}",
                'Kursname': kurs['kurs_name'],
                'Note': kurs['note'],
                'Semester': kurs['semester'],
                'Credits': kurs['credits'],
                'Abgeschlossen am': kurs['abgeschlossen_am'],
                'Status': 'Bestanden' if kurs['note'] <= 4.0 else 'Nicht bestanden'
            })
        return kurse_liste
    
    def __str__(self):
        return f"{self.vorname} {self.nachname} ({self.student_id}) - {self.durchschnittsnote_berechnen()} Schnitt"