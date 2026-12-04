from functools import reduce

students = {
    "Aarav": (88, 76, 92, 84),
    "Diya": (64, 58, 72, 66),
    "Rohan": (45, 38, 52, 49),
    "Ananya": (96, 94, 91, 95),
    "Kabir": (32, 28, 41, 35),
}


def get_total(marks):
    total = 0
    for mark in marks:
        total = total + mark
    return total


def get_grade(percentage):
    if percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"


def get_result(marks):
    total = get_total(marks)
    percentage = (total / 400) * 100
    grade = get_grade(percentage)
    return total, percentage, grade


print("--- Student Totals ---")
for name, marks in students.items():
    print(name + ": " + str(get_total(marks)))

print("\n--- Student Result Reports ---")
for name, marks in students.items():
    total, percentage, grade = get_result(marks)
    print(
        name
        + " | Total: "
        + str(total)
        + "/400 | Percentage: "
        + str(percentage)
        + "% | Grade: "
        + grade
    )

picked_student = "Rohan"
picked_marks = students[picked_student]
grace_marks = list(map(lambda m: m + 5 if m + 5 <= 100 else 100, picked_marks))
below_40_marks = list(filter(lambda m: m < 40, picked_marks))

print("\n--- Grace & Below-40 Check (" + picked_student + ") ---")
print("Original marks:", picked_marks)
print("Marks after +5 grace (max 100):", grace_marks)
print("Original marks below 40:", below_40_marks)

totals = []
for name, marks in students.items():
    totals.append(get_total(marks))

highest_total = reduce(lambda a, b: a if a > b else b, totals)

topper_name = ""
for name, marks in students.items():
    if get_total(marks) == highest_total:
        topper_name = name

print("\n--- Topper ---")
print("All totals:", totals)
print("Topper:", topper_name, "with", highest_total, "marks")
