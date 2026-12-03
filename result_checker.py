# Project 2 - Student Result Checker

name = input("Enter student name: ")
score = int(input("Enter score 0-100: "))

print("--- RESULT FOR", name, "---")
print("Score:", score)

if score >= 70:
    print("Grade: A - Excellent!")
elif score >= 60:
    print("Grade: B - Very Good!")
elif score >= 50:
    print("Grade: C - Good!")
elif score >= 40:
    print("Grade: D - Pass")
else:
    print("Grade: F - Fail, try again")
