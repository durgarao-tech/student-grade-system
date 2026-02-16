def calculate_average(marks):
    return sum(marks) / len(marks)

def assign_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    else:
        return "C"

def main():
    students = {}

    while True:
        print("\n1. Add Student")
        print("2. Display Students")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            marks = list(map(int, input("Enter marks separated by space: ").split()))
            students[name] = marks

        elif choice == "2":
            for name, marks in students.items():
                avg = calculate_average(marks)
                grade = assign_grade(avg)
                print(f"{name} → Avg: {avg:.2f}, Grade: {grade}")

        elif choice == "3":
            break

if __name__ == "__main__":
    main()
