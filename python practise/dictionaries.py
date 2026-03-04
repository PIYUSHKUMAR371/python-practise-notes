# Dictionaries

# No example was present in practise.py yet – add your own examples here.

# sample dictionary
student = {
    "name": "Alice",
    "age": 20,
    "courses": ["Math", "Science"]
}

print(student["name"])
student["graduated"] = False
for key, value in student.items():
    print(key, value)
