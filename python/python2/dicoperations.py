students = {
    "Arun": 75,
    "Priya": 92,
    "Kumar": 45,
    "Sharu": 65,
    "Ravi": 35
}

for student,marks in students.items():

  print(student,marks)

def finding_topper():
    highest = 0
    topper = ""

    for student, marks in students.items():
        if marks > highest:
            highest = marks
            topper = student

    print("Topper:", topper)
    print("Highest marks:", highest)

finding_topper()

def calculating_average():
    total=0
    average=0

    for student,marks in students.items():
        if marks>0:
            total=total+marks
            average=total/len(students)
    print(total)
    print(average)

calculating_average()

def find_passed():
    for student,marks in students.items():
        if marks>=50:
            print(student,marks)
find_passed()

def find_failed():
    for student,marks in students.items():
        if marks<50:
            print(student,marks)
find_failed()