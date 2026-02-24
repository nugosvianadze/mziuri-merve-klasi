"""
Exercise 1: Nested Dictionary Manipulation

You have the following data representing students and their scores in subjects:

students = {
    "Alice": {"Math": 90, "Physics": 85, "Chemistry": 78},
    "Bob": {"Math": 72, "Physics": 88, "Chemistry": 91},
    "Charlie": {"Math": 95, "Physics": 92, "Chemistry": 89},
}


Tasks:

Calculate the average score of each student.

Find the subject in which each student scored the highest.

Create a new dictionary mapping subjects to the list of students who scored above 80 in that subject.

"""

students = {
    "Alice": {"Math": 90, "Physics": 85, "Chemistry": 78},
    "Bob": {"Math": 72, "Physics": 88, "Chemistry": 91},
    "Charlie": {"Math": 95, "Physics": 67, "Chemistry": 89},
}
# {"Charlie": "Math"}
highest_student_score = {}
# for student, subjects in students.items():
#     grades = 0
#     for subject, score in subjects.items():
#         grades += score
#     avg = grades / len(subjects)
#     print(avg)
#
# for student, subjects in students.items():
#     is_first = True
#     best_subject = ""
#     best_grade = 0
#     for subject, score in subjects.items():
#         if is_first:
#             best_subject = subject
#             best_grade = score
#             is_first = False
#         else:
#             if best_grade < score:
#                 best_grade = score
#                 best_subject = subject
#     highest_student_score[student] = best_subject
#
# # {'Alice': 'Math', 'Bob': 'Chemistry', 'Charlie': 'Math'}
#
# best_student = {}
# is_first = True
# best_grade = None
#
# for student, subject in highest_student_score.items():
#     if is_first:
#         best_grade = students[student][subject]
#         is_first = False
#     else:
#         if best_grade < students[student][subject]:
#             best_grade = students[student][subject]
#             best_student.clear()
#             best_student[student] = {"subject": subject, "grade": best_grade}
#
# print(best_student)

best_students = {}

# for student, subjects in students.items():
#     for subj, grade in subjects.items():
#         if grade > 85:
#             if subj not in best_students:
#                 best_students[subj] = []
#             best_students[subj].append(student)

print(best_students)