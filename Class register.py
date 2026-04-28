#Classroom attendance register Program
import time
print("--CLASSROOM ATTENDANCE SYSTEM--")
time.sleep(1)
print("ENTER THE REQUIRED INFORMATION OR 'Q' TO QUIT")
time.sleep(1)

print()
while True:
    Class = input("Name of class: ")
    if Class.lower() == "q":
        print("Goodbye")
        exit()
    week_input = input("Week number: ")
    if week_input.lower() == "q":
        print("Goodbye")
        exit()
    if not week_input.isdigit():
        print("Error: Please enter in a number or 'q' to quit")
    else:
        week = int(week_input)
        if week < 1 or week > 14:
            print("Value must be between 1 and 14")
            week_input = input("Week number: ")

    days_input = input("Number of days school opened this week: ")
    if days_input.lower() == "q":
        print("Goodbye")
        exit()
    if not days_input.isdigit():
        print("Error: Please enter in a number")
    else:
        school_days = int(days_input)
        if school_days < 1 or school_days > 5:
            print("Value must be between 1 and 5")
            days_input = input("Number of days school opened this week: ")
    break
students = 0
total_attendance = 0           
    
while True:
    
    print()
    student_name = input("Student's name: ")
    if student_name.lower() == "q":
        break
    elif student_name.isdigit():
        print("Error: Name must be a string of letters!")
        student_name = input("Student's name: ")
    attendance = input(f"{student_name}'s attendance for week {week}: ") #max attendance is 10 for a school week
    if attendance.lower == "q":
        break
    if not attendance.isdigit():
        print("Error: Attendance value should be a number")
    else:
        student_attendance = int(attendance)
        if student_attendance > 10 or student_attendance < 0:
            print("Attendance value must be between 1 and 10!")
            attendance = input(f"{student_name}'s attendance for week {week}: ")
    total_attendance = total_attendance + student_attendance
    students += 1

if students > 0:
    Attendance_obtainable = 2 * school_days * students
    Attendance_obtained = total_attendance
    Average_attendance = Attendance_obtained * 100 / Attendance_obtainable
    print(f"Number of students entered: {students}")
    print(f"Average attendance for {Class} = {Average_attendance}%")
else:
    print("No student was entered")


        
