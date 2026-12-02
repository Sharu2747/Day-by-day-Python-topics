students = {
    "Arun": 75,
    "Priya": 92,
    "Kumar": 85,
    "Sharu": 65
}
def find_student():
   for student,marks in students.items():
    if marks >= 80:
     print(student,marks)

def find_highest():
    highest = 0
    topper = ""

    for student, marks in students.items():
        if marks > highest:
            highest = marks
            topper = student

    print("Topper:", topper)
    print("Highest marks:", highest)

find_highest()

def count_passed():
   count=0

   for student, marks in students.items():
     if marks>=50:
      count=count+1
   print("No of students passed:",count)

count_passed()
