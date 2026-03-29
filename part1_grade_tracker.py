# Task 1 — Data Parsing & Profile Cleaning
print("\n# Task 1 — Data Parsing & Profile Cleaning:\n")
# Raw student data
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# 1. Loop through raw_students and for each student, produce a cleaned version where:

for student in raw_students:

    # a. name has leading/trailing whitespace removed and is converted to Title Case.
    name = student["name"].strip().title()

    # b. roll is converted to an integer.
    roll = int(student["roll"])

    # c. marks_str is converted to a list of integers.
    marks = [int(mark) for mark in student["marks_str"].split(", ")]

    # cleaned student dictionary
    cleaned_student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

# 2. Validate the cleaned name to ensure it contains only alphabetic characters and spaces.

    words = name.split()
    is_valid = all(word.isalpha() for word in words)

    if is_valid:
        print(f"{name} : ✓ Valid name")
    else:
        print(f"{name} : ✗ Invalid name")

# Print a formatted profile card for each cleaned student using f-strings:
    print("=" * 30)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("=" * 30)

# Print name in ALL CAPS and lowercase for roll 103
for student in raw_students:
    if student["roll"] == "103":
        name = student["name"].strip().title()
        print(f"Name in ALL CAPS: {name.upper()}")
        print(f"Name in lowercase: {name.lower()}")


# Task 2 — Marks Analysis Using Loops & Conditionals 
print("\n# Task 2 — Marks Analysis Using Loops & Conditionals:\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# 1. Using a for loop, print each subject alongside its marks and a grade label
total = 0
highest_mark = marks[0]
lowest_mark = marks[0]
highest_subject = subjects[0]
lowest_subject = subjects[0] 

for i in range(len(subjects)):
    subject = subjects[i]
    score = marks[i]

    if 90 <= score <= 100:
        grade = "A+"
    elif 80 <= score <= 89:
        grade = "A"
    elif 70 <= score <= 79:
        grade = "B"
    elif 60 <= score <= 69:
        grade = "C"
    else:
        grade = "F"

    print("\nSubject Report")
    print(f"{subject} : {score} marks  -> Grade {grade}")

    # Total marks (sum of all subjects)
    total += score

    # Average marks (rounded to 2 decimal places)
    average = total / len(marks)

    # Highest scoring subject (name + marks)
    if score > highest_mark:
        highest_mark = score
        highest_subject = subject

    # Check lowest
    if score < lowest_mark:
        lowest_mark = score
        lowest_subject = subject

print("\nSummary")
print(f"Total Marks          : {total}")
print(f"Average Marks        : {average:.2f}")
print(f"Highest Scoring      : {highest_subject} ({highest_mark})")
print(f"Lowest Scoring       : {lowest_subject} ({lowest_mark})")

# 3. Using a while loop, simulate a marks-entry system that allows adding new subjects:
new_subjects_added = 0

while True:
    subject = input("\nEnter subject name (or type 'done' to stop): ")

    if subject.strip().lower() == "done":
        break

    mark_input = input(f"Enter marks for {subject} (0-100): ")

    if not mark_input.isdigit():
        print("Invalid input! Marks must be a number.")
        continue

    mark = int(mark_input)

    if mark < 0 or mark > 100:
        print("Invalid input! Marks must be between 0 and 100.")
        continue

    subjects.append(subject)
    marks.append(mark)
    new_subjects_added += 1

    print(f"Added {subject} with {mark} marks")

# Calculate updated totals and averages after adding new subjects
    updated_total = sum(marks)
    updated_average = updated_total / len(marks) 

    print("\nUpdated Report")
    print("-" * 40)
    print(f"New subjects added   : {new_subjects_added}")
    print(f"Updated Average      : {updated_average:.2f}")


# Task 3 — Class Performance Summary 
print("\n# Task 3 — Class Performance Summary:\n") 

class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma",   [55, 68, 49, 72, 61]),
    ("Priya Nair",    [91, 85, 88, 94, 79]),
    ("Karan Mehta",   [40, 55, 38, 62, 50]),
    ("Sneha Pillai",  [75, 80, 70, 68, 85]),
]

print("Name              | Average | Status")
print("-" * 40)

pass_count = 0
fail_count = 0

topper_name = ""
topper_average = 0

total_of_averages = 0

for name, marks in class_data:

    average = sum(marks) / len(marks)
    average = round(average, 2)

    if average >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    print(f"{name:17} | {average:7.2f} | {status}")

    # Find topper
    if average > topper_average:
        topper_average = average
        topper_name = name

    # Add to class total
    total_of_averages += average

# Class average
class_average = total_of_averages / len(class_data)

print("\nSummary")
print("-" * 40)
print(f"Passed Students : {pass_count}")
print(f"Failed Students : {fail_count}")
print(f"Class Topper    : {topper_name} ({topper_average:.2f})")
print(f"Class Average   : {class_average:.2f}")




#Task 4 — String Manipulation Utility
print("\n# Task 4 — String Manipulation Utility:\n")

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# 1. Strip spaces
clean_essay = essay.strip()
print("1. Clean Essay:")
print(clean_essay)

# 2. Convert to Title Case
title_essay = clean_essay.title()
print("\n2. Title Case:")
print(title_essay)

# 3. Count of "python"
python_count = clean_essay.count("python")
print(f"\n3. Number of times 'python' appears: {python_count}")

# 4. Replace "python" with "Python 🐍"
replaced_essay = clean_essay.replace("python", "Python 🐍")
print("\n4. Replaced Essay:")
print(replaced_essay)

# 5. Split 
sentences = clean_essay.split(". ")
print("\n5. List of Sentences:")
print(sentences)

# 6. Print numbered sentences
print("\n6. Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    # Add a period if missing
    if not sentence.endswith("."):
        sentence += "."

    print(f"{i}. {sentence}")