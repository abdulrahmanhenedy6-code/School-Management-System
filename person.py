
class  Person():
    def __init__(self , name , age ,kind):
        self.name = name
        if age <= 0 :
            raise ValueError("Age must be greater than 0 ")
        self.__age = age
        self.kind = kind
        self.classroom = None
    
    @property
    def age(self):
        return  self.__age
    @property
    def clasroom_name(self):
        return (self.classroom.name if self.classroom is not None else "There isn't")

class Student(Person):
    def __init__(self , name , age , school_year):
        super().__init__(name , age , "Student" )
        self.school_year = school_year
    def __str__(self): 
        return (f"Position: {self.kind} \n"
        f"Name: {self.name}\n"
        f"Age: {self.age}\n"
        f"School Year: {self.school_year}\n"
        f"Classroom : {self.clasroom_name}\n")



class Teacher(Person):
    def __init__(self , name , age , subject):
        super().__init__(name , age , "Teacher")
        self.subject = subject
    def __str__(self):
        return (f"Position: {self.kind} \n"
        f"Name: {self.name}\n"
        f"Age: {self.age}\n"
        f"Subject: {self.subject}\n"
        f"Classroom : {self.clasroom_name}\n")

