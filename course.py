"""
Ostfalia Course Manager - Course Module
Defines the Course class that represents individual academic courses
"""

class Course:
    def __init__(self, name, dozent, semester, credits, note=None):
        """
        Initialize a new Course instance
        
        Args:
            name (str): Course name
            dozent (str): Professor/instructor name
            semester (int): Semester number when course is taken
            credits (int): ECTS credits for the course
            note (float, optional): Grade received (1.0-5.0). Defaults to None.
        """
        self.name = name
        self.dozent = dozent
        self.semester = semester
        self.credits = credits
        self.note = note
        # Course is considered completed if a grade is provided
        self.abgeschlossen = note is not None
    
    def abschliessen(self, note):
        """
        Mark the course as completed with a grade
        
        Args:
            note (float): Grade received (1.0-5.0)
        """
        self.note = note
        self.abgeschlossen = True
        print(f"Course {self.name} completed with grade {note}")
    
    def get_leistungspunkte(self):
        """
        Calculate earned credit points
        
        Returns:
            int: Credits earned if course is passed (grade <= 4.0), otherwise 0
            Note: In German grading system, 1.0-4.0 is passing, 5.0 is failing
        """
        if self.abgeschlossen and self.note <= 4.0:
            return self.credits
        return 0
    
    def to_dict(self):
        """
        Convert course data to dictionary format
        
        Returns:
            dict: Course information in dictionary format, suitable for display or export
        """
        return {
            'Kursname': self.name,
            'Dozent': self.dozent,
            'Semester': self.semester,
            'Credits': self.credits,
            'Note': self.note if self.note else 'Not completed',
            'Status': 'Completed' if self.abgeschlossen else 'Active'
        }
    
    def __str__(self):
        """
        String representation of the course for printing
        
        Returns:
            str: Formatted string with course details
        """
        # Note: The original code had incomplete string formatting
        # Fixed version would typically look like:
        status = "Completed" if self.abgeschlossen else "Active"
        note_info = f" - Grade: {self.note}" if self.abgeschlossen else ""
        return f"{status}: {self.name} ({self.dozent}) - {self.credits} ECTS{note_info}"