# Name=Payal
#date=03/11/2025
#experiment title=building a Student Marks Analyzer
import os
from typing import Dict, Tuple, List


def grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'

# Get data from user
n = int(input("Enter number of students: "))
students = {}

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks

# Analysis
marks_list = list(students.values())
top = max(marks_list)
avg = sum(marks_list) / len(marks_list)

passed = [name for name, m in students.items() if m >= 40]
failed = [name for name, m in students.items() if m < 40]

# Output
print("\n--- Student Marks Report ---")
print(f"Top Score: {top}")
print(f"Average Score: {avg:.2f}")
print(f"Total Passed: {len(passed)}")
print(f"Total Failed: {len(failed)}")

print("\nName\tMarks\tGrade")
print("----------------------")
for name, marks in students.items():
    print(f"{name}\t{marks}\t{grade(marks)}")

print("\nPassed Students:", passed)
print("Failed Students:", failed)

