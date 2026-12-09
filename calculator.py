import csv
import os


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks: "))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def calculate_result():
    name = input("Enter student name: ")

    while True:
        try:
            n = int(input("Enter number of subjects: "))

            if n > 0:
                break

            print("Enter at least one subject.")

        except ValueError:
            print("Enter a valid whole number.")

    subjects = []
    marks = []

    for i in range(n):
        subject = input(f"Enter subject {i+1} name: ")
        subjects.append(subject)
        marks.append(get_marks(subject))

    total = sum(marks)
    percentage = total / (n * 100) * 100
    grade = get_grade(percentage)

    print("\n========== REPORT CARD ==========")
    print("Student:", name)

    for i in range(n):
        print(f"{subjects[i]:20} {marks[i]:.2f}")

    print("---------------------------------")
    print(f"Total: {total} / {n * 100}")
    print(f"Percentage: {percentage:.2f}%")
    print("Grade:", grade)
    print("=================================")

    file_exists = os.path.exists("results.csv")

    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Name", "Subjects", "Total Marks",
                "Maximum Marks", "Percentage", "Grade"
            ])

        writer.writerow([
            name, n, total, n * 100,
            round(percentage, 2), grade
        ])

    print("\nResult saved successfully!")


def view_results():
    if not os.path.exists("results.csv"):
        print("No student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    with open("results.csv", "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            print(" | ".join(row))


while True:
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("1. Calculate Student Grade")
    print("2. View Previous Results")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculate_result()

    elif choice == "2":
        view_results()

    elif choice == "3":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice. Please try again.")

input("\nPress Enter to exit...")