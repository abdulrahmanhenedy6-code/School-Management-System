import os , time
from school import School
from classroom import Classroom
from person import Teacher , Student

my_school = School("Abdulrahman's School ")

def clear():
    '''This Function clears the screen'''
    os.system("cls" if os.name == "nt" else "clear")

def pause_and_clear():
    time.sleep(2)
    clear()


def invalid_choice(name):
    '''This function prints Invalidation Message'''
    print(f"This Invalid {name}")
    pause_and_clear()

def is_valid_age(age ):
    '''This function return int(age) if it is valid else return False'''
    try :
        age = int(age)
        if age <= 0 :
            invalid_choice("Age")
            return None
        else:
            return age
    except ValueError:
        invalid_choice("Age")
        return None


def print_successful(massage):
    '''This function prints message for success operation'''
    print(massage)
    pause_and_clear()


def enter_to_class(group_name , people_list ):
    '''This function adds a teacher or student for a specific class room the user choices it'''
    print("Classrooms: ")
    for index , i in  enumerate(my_school.classrooms):
        print(f"{index +1 }. {i.name}")
    choiced_class = input("Enter Your Number Choice: \n")
    print(f"{group_name} :")
    for index , i in enumerate(people_list):
        print(f"{index +1 }. {i.name}")
    choiced_person = input("Enter Your Number Choice: \n")
        
    try :
        index_class = (int(choiced_class) -1)
        index_person= (int(choiced_person) -1)
        classroom = my_school.classrooms[index_class]
        person = people_list[index_person]
        classroom.add_member(person)
        print_successful(f"Now Sir. {person.name} at {classroom.name}")
        
    except  (ValueError , IndexError):
        print("This Invalid choice")
        pause_and_clear()

def has_required_data(people_list):
    '''
    This Function returns the user to main menu if data is Incomplate
    '''
    if len(people_list) == 0 or len(my_school.classrooms) == 0 :
            print("Incomplate Data")
            pause_and_clear()
            return False
    return True





running = True 
while running:
    choice = input("======== School Management System ========\n"
"1. Add Student\n"
"2. Add Teacher\n"
"3. Create Classroom\n"
"4. Assign Teacher to Classroom\n"
"5. Enroll Student in Classroom\n"
"6. Show All Students\n"
"7. Show All Teachers\n"
"8. Show All Classrooms\n"
"9. Show Classroom Details\n"
"10. Search Person\n"
"11. Exit\n"
"Enter Your Choice Number :\n")
    clear()

    if choice == "1":
        name = input("Enter student's name :\n")
        age = input("Enter student's age :\n")
        age = is_valid_age(age )
        if  age is None:
            continue
        year_school = input("Enter student's year school :\n")
        student = Student(name , age , year_school)
        my_school.students.append(student)
        print_successful("Student Has Been Added Successfully")
        
    elif  choice == "2":
       name = input("Enter teacher's name :\n")
       age = input("Enter teacher's age :\n")
       age = is_valid_age(age )
       if age is None:
           continue
       subject = input("Enter teacher's teaching subject :\n")
       teacher = Teacher(name , age , subject)
       my_school.teachers.append(teacher)
       print_successful("Teacher Has Been Added Successfully")
    elif choice == "3":
        name_class = input("Enter classroom name : \n") 
        classroom = Classroom(name_class)
        my_school.classrooms.append(classroom)
        print_successful("Classroom Has Been Added Successfully")
    elif choice == "4":
        if not has_required_data(my_school.teachers):
           continue
        enter_to_class("Teachers" , my_school.teachers) 
    elif choice == "5":
        if not has_required_data(my_school.students):
            continue
        enter_to_class("Students" , my_school.students) 
    elif choice == "6":
        print("=====All Students=====")
        for i in my_school.students:
            print(i)
        input("Press Enter to Continue")
        clear()
    elif choice == "7":
        print("=====All Teachers=====")
        for i in my_school.teachers:
            print(i) 
        input("Press Enter to Continue")
        clear()
    elif choice == "8":
        print("=====All Classrooms=====")
        for i in my_school.classrooms:
            print(i.name)       
        input("Press Enter to Continue")
        clear()
    elif choice == "9" :
        if  len(my_school.classrooms) == 0 :
            print("Incomplate Data")
            pause_and_clear()
            continue
        for index , i in enumerate(my_school.classrooms):
            print(f"{index +1}. {i.name}")
        choiced_class = input("Enter The Classroom Number :\n")
        try :
            index_class = (int(choiced_class) -1)
            print("=====Teachers====")
            teachers =0
            for i in my_school.classrooms[index_class].members:
                if i.kind == "Teacher" :
                    print(i , end = "____\n")
                    teachers += 1
            if teachers == 0:
                print("There Aren't any Teachers")
            print("=====Students====")
            students_number = 0
            for i in my_school.classrooms[index_class].members:
                if i.kind == "Student" :
                    print(i , end = "____\n")
                    students_number += 1
            if students_number == 0:
                print("There Aren't any Students")
            print("=====Total Studets====")
            print(students_number )
            input("Press Enter to continue")
            clear()
        except  (ValueError , IndexError):
            print("This Invalid choice")
            pause_and_clear()

    elif choice == "10":
        name = input("Enter The name that you wanna search it : \n")
        members = my_school.students + my_school.teachers
        counter = 0
        for i in members:
            if name == i.name:
                print(i)
                counter += 1
        if counter == 0:
            print(f"{name} is not found")
            pause_and_clear()
        input("Press Enter To Continue")
        clear()
    elif choice == "11":
       running = False
       clear()
    else:
        invalid_choice("Choice")



