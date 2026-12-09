# Student Record Manager

# List: stores all student records
students = []

# Tuple: predefined grades (min marks, grade)
GRADES = ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (0, "F"))


def add_students():
    n = int(input("How many students do you want to add? "))
    for i in range(n):
        print(f"\nStudent {i + 1}")
        # Dictionary: stores one student's details
        student = {
            "name": input("Name: "),
            "age": int(input("Age: ")),
            "marks": float(input("Marks (0-100): ")),
            "city": input("City: "),
        }
        students.append(student)
    print("\nStudents added successfully!")


def show_all():
    if not students:
        print("No records found.")
        return
    print(f"\n{'Name'}{'Age'}{'Marks'}{'City'}")
    print("-" * 44)
    for s in students:
        print(f"{s['name']}{s['age']}{s['marks']}{s['city']}")


def search_student():
    name = input("Enter name to search: ").strip().lower()
    found = False
    for s in students:
        if s["name"].lower() == name:
            print(f"\nName: {s['name']}")
            print(f"Age:  {s['age']}")
            print(f"Marks: {s['marks']}")
            print(f"City: {s['city']}")
            found = True
    if not found:
        print("Student not found.")


def find_topper():
    if not students:
        print("No records found.")
        return
    topper = max(students, key=lambda s: s["marks"])
    print(f"\nTopper: {topper['name']} with {topper['marks']} marks "
          f"(City: {topper['city']})")


def get_grade(marks):
    for min_marks, grade in GRADES:
        if marks >= min_marks:
            return grade


def find_grade():
    if not students:
        print("No records found.")
        return
    print(f"\n{'Name'}{'Marks'}{'Grade'}")
    print("-" * 30)
    for s in students:
        print(f"{s['name']}{s['marks']}{get_grade(s['marks'])}")


def unique_cities():
    if not students:
        print("No records found.")
        return
    # Set: keeps only unique cities
    cities = set()
    for s in students:
        cities.add(s["city"].title())
    print("\nUnique cities:", ", ".join(sorted(cities)))
    print("Total unique cities:", len(cities))


# Main program
while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Students")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Find Topper")
    print("5. Find Grades")
    print("6. Unique Cities")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        add_students()
    elif choice == "2":
        show_all()
    elif choice == "3":
        search_student()
    elif choice == "4":
        find_topper()
    elif choice == "5":
        find_grade()
    elif choice == "6":
        unique_cities()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number from 1 to 7.")
