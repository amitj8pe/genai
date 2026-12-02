class Student:
    def __init__(self, name, grade):
        self.name=name
        self.grade=grade

    def display(self):
        print (f"Name: {self.name} - {self.grade}")
        

john = Student("Jonathan", 9)
john.display()