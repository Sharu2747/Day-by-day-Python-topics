students = {
    "Arun": 85,
    "Priya": 92,
    "Kumar": 35,
    "Sharu": 45
}




def pass_students():
  

  for student,marks in students.items():

    if marks>=50:
      print(student,marks)

pass_students()



