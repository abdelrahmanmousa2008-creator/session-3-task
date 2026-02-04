students = [
    {"name": "ahmed", "grades": [80, 90, 100]},
    {"name": "omar", "grades": [92, 85, 91]},
    {"name": "hamza", "grades": [65, 78, 53]}
]




for student in students:
    average = sum(student["grades"]) / len(student["grades"])
    print(f"{student['name']} has an average grade of {average:.2f}")

