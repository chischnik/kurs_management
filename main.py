# Import the CourseManager class from the course_manager module
from course_manager import CourseManager

def main():
    # Create an instance of CourseManager
    manager = CourseManager()
    
    # Check if there are no courses and add sample courses if needed
    if len(manager.kurse) == 0:
        print("Adding sample courses...")
        # Define sample courses as tuples (name, professor, semester, credits)
        beispiel_kurse = [
            ("Programmierung 1", "Prof. Schmidt", 1, 5),
            ("Mathematik 1", "Prof. Weber", 1, 6),
            ("Datenbanken", "Prof. Müller", 2, 4),
            ("Webentwicklung", "Prof. Fischer", 2, 5),
        ]
        # Add each sample course to the manager
        for name, dozent, semester, credits in beispiel_kurse:
            manager.fuege_kurs_hinzu(name, dozent, semester, credits)
    
    # Main program loop
    while True:
        # Display menu
        print("\n" + "="*40)
        print("OSTFALIA COURSE MANAGER")
        print("="*40)
        print("1. Add new course")
        print("2. Complete course")
        print("3. Show all courses")
        print("4. Show courses by semester")
        print("5. Show study report")
        print("6. Exit")
        
        # Get user input
        choice = input("Choose an option (1-6): ").strip()
        
        # Option 1: Add new course
        if choice == '1':
            print("\n--- Add New Course ---")
            try:
                name = input("Course name: ").strip()
                dozent = input("Professor: ").strip()
                semester = int(input("Semester: "))
                credits = int(input("ECTS credits: "))
                
                # Validate input and add course
                if name and dozent:
                    manager.fuege_kurs_hinzu(name, dozent, semester, credits)
                else:
                    print("Course name and professor must be filled out")
            except ValueError:
                print("Please enter valid numbers")
        
        # Option 2: Complete a course
        elif choice == '2':
            print("\n--- Complete Course ---")
            manager.zeige_alle_kurse()  # Show all courses first
            kurs_name = input("Course name: ").strip()
            try:
                # Get and validate grade
                note = float(input("Grade (1.0-5.0): ").replace(',', '.'))
                if 1.0 <= note <= 5.0:
                    manager.kurs_absolvieren(kurs_name, note)
                else:
                    print("Grade must be between 1.0 and 5.0")
            except ValueError:
                print("Please enter a valid grade")
        
        # Option 3: Display all courses
        elif choice == '3':
            manager.zeige_alle_kurse()
            input("\n⏎ Press Enter...")  # Pause before continuing
        
        # Option 4: Show courses by semester
        elif choice == '4':
            try:
                semester = int(input("Which semester to show? "))
                manager.zeige_kurse_nach_semester(semester)
                input("\n⏎ Press Enter...")
            except ValueError:
                print("Please enter a valid semester number")
        
        # Option 5: Generate study report
        elif choice == '5':
            manager.erstelle_bericht()
            input("\n⏎ Press Enter...")
        
        # Option 6: Exit program
        elif choice == '6':
            print("Exiting program...")
            manager.speichere_in_excel()  # Save to Excel before exiting
            break
        
        # Handle invalid menu choices
        else:
            print("Invalid input")

# Standard Python idiom to run main() when executed directly
if __name__ == "__main__":
    main()