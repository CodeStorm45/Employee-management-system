students = {
    "Arun": 85,
    "Bala": 72,
    "Chris": 91,
    "David": 68,
    "Esha": 95
}

for student in students.items():
    student_name = student[0]
    student_score = student[1]
    def highest():
        if student_score > 90:
            print(f"the highest scorer of the student name is {student_name} with the score of {student_score}")

        else:
            print("No students found")

highest()
