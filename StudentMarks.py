class StudentMarks:
    
    name = ''
    marks = 0.0

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def Grade(self):
        if self.marks >= 80:
            print(f"{self.name} has {self.marks} and Grade is A")
        elif self.marks >= 60:
            print(f"{self.name} has {self.marks} and Grade is B")
        elif self.marks >=40:
            print(f"{self.name} has {self.marks} and Grade is C")

        else:
            print("")