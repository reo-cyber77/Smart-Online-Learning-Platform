class Course:
    def __init__(self, student_name, course_name):
        self.student_name = student_name
        self.course_name = course_name

    def start_lesson(self):
        pass

    def take_quiz(self):
        pass

    def generate_certificate(self):
        pass


class CyberSecurityCourse(Course):
    def __init__(self, student_name, course_name):
        super().__init__(student_name, course_name)
    
    def start_lesson(self):
        print('--- COURSE DETAILS ---',
              f'\nStudent: {self.student_name}',
              '\nCourse: Cybersecurity Course')
        print('\nLesson Started: Ethical Hacking Basics')
    
    def take_quiz(self):
        print('Quiz Status: Passed',
              '\nScore: 9/10')
    
    def generate_certificate(self):
        print('\nCertificate Status:',
              '\nCertificate Ready for Download')
        

class ProgrammingCourse(Course):
    def __init__(self, student_name, course_name):
        super().__init__(student_name, course_name)
    
    def start_lesson(self):
        print('--- COURSE DETAILS ---',
              f'\nStudent: {self.student_name}',
              '\nCourse: Programming Course')
        print('\nLesson Started: Python Variables and Loops')
    
    def take_quiz(self):
        print('Quiz Status: Passed',
              '\nScore: 10/10')
    
    def generate_certificate(self):
        print('\nCertificate Status:',
              '\nProgramming Certificate Generated')
        

class DesignCourse(Course):
    def __init__(self, student_name, course_name):
        super().__init__(student_name, course_name)
    
    def start_lesson(self):
        print('--- COURSE DETAILS ---',
              f'\nStudent: {self.student_name}',
              '\nCourse: Design Course')
        print('\nLesson Started: UI/UX Fundamenta')
    
    def take_quiz(self):
        print('Quiz Status: Passed',
              '\nScore: 8/10')
    
    def generate_certificate(self):
        print('\nCertificate Status:',
              '\nDesign Certificate Generated')
        
    


print('=== SMART ONLINE LEARNING PLATFORM ===')
while True:
    name = input('Student Name: ')
    course = input('Choose Course: ')
    if course == 'Cybersecurity':
        cybersecurity = CyberSecurityCourse(name, course)
        cybersecurity.start_lesson()
        cybersecurity.take_quiz()
        cybersecurity.generate_certificate()
    elif course == 'Programming':
        prog = ProgrammingCourse(name, course)
        prog.start_lesson()
        prog.take_quiz()
        prog.generate_certificate()

    elif course == 'Design':
        design = DesignCourse(name, course)
        design.start_lesson()
        design.take_quiz()
        design.generate_certificate() 
    elif course == 'Exit':
        print('Exiting....')
        break
    else:
        print('Invalid Input!')
