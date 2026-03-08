from Student import Student

students = []

def addStudent():
    global students
    student_data = {
        "name": input("Enter Student name: "),
        "year": int(input("Enter Student Year: ")),
        "roll_number": int(input("Enter Student's roll number: "))
    }
    len_subjects = int(input("How many Subjects does the Student Have?: "))
    subjects = {}
    for x in range(len_subjects):
        sname = input("Subject Name: ").lower()
        subjects[sname] = float(input("Marks: "))

    students.append(Student(*student_data.values(), **subjects))

def listStudents(delimiter="\t"):
    global students
    print("Index", "Name", "Year", "Roll Number", sep=delimiter)
    print("====", "====", "====", "====", sep=delimiter)
    for y,x in enumerate(students):
        print(y+1, x.name, x.year, x.roll_number, sep=delimiter)
    print()

def readStudent():
    global students
    idx = int(input("Énter Student Index: " ))
    student = students[idx-1]
    print("Student Details:\n============")
    print(f"Name: {student.name}\nRoll Number: {student.roll_number}\nYear: {student.year}\nSubjects: {student.subjects_len}")
    print("====\t====\t====")
    for x in student.subjects:
        print(f"{x}\t{student.subjects[x]}\t{student.evaluateGrade(x)}")

def deleteStudent():
    global students
    idx = int(input("Enter Student Index: "))
    student = students.pop(idx - 1)
    print(f"Student {student.name} with Roll Number {student.roll_number} at {idx} has been Removed.")

menu_options = {
    "l": ("List students", listStudents),
    "a": ("Ädd a Student", addStudent),
    "r": ("Read Student Data", readStudent),
    "d": ("Remove Student", deleteStudent),
    "q": ("Quit the Program", exit),
    "h": ("Help Menu", lambda: ...)
}

while True:
    print("Help menu\nKey = Action")
    for key, data in menu_options.items():
        print(f"{key}\t{data[0]}")

    try:
        usr_input = input("Enter a Choice: ").lower()
        func = menu_options[usr_input][1]
        func()
    except KeyError:
        print("The choice is invalid")
    except KeyboardInterrupt:
        print("Exit function Invoked")
        exit()