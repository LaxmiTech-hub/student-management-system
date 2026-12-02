
students = [
    {"id": 1, "name": "Laxmi", "course": "BCA"},
    {"id": 2, "name": "Rahul", "course": "BCA"},
    {"id": 3, "name": "Sneha", "course": "BBA"}
]


def display_students():
    for student in students:
        print(student)


def search_student(name):
    for student in students:
        # BUG: Search is case-sensitive!
        if student["name"].lower() == name.lower():
            return student

    return "Student not found"


def add_student(student_id, name, course):
    students.append({
        "id": student_id,
        "name": name,
        "course": course
    })


if __name__ == "__main__":
    display_students()

    print(search_student("laxmi"))
