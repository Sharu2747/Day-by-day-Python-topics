students = {
    "Arun": 75,
    "Priya": 92,
    "Kumar": 85,
    "Sharu": 65
}

def display_students():
   for student,marks in students.items():
      print(student,marks)

def find_topper():
   highest=0
   topper=""
   for student,marks in students.items():
      if marks>highest:
         highest=marks
         topper=student
   print(highest)
   print(topper)

def calculate_average():
   total=0
   average=0
   for student,mark in students.items():
      if mark != 0:
         total=total+mark
   average=total/(len(students))

   print(total)
   print(average)

def count_passed():
   count=0
   for student , mark in students.items():
      if mark >=50:
         count=count+1
   print("no of student passed",count)

display_students()
find_topper()
calculate_average()
count_passed()