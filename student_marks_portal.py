
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    return "F"


def main():
    marks = []

    while True:
        print("\n1. Enter Marks")
        print("2. View Marks")
        print("3. Calculate Grade")
        print("4. Publish Result")
        print("5. Correction Request")
        print("6. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            try:
                new_marks = [
                    int(input("Enter mark: ")) for _ in range(3)
                ]
                if any(m < 0 or m > 100 for m in new_marks):
                    print("Invalid marks!")
                else:
                    marks = new_marks
                    print("Marks saved!")
            except ValueError:
                print("Enter valid numbers!")

        elif ch in ["2", "3", "4"]:
            if not marks:
                print("Enter marks first!")
                continue

            avg = sum(marks) / len(marks)

            if ch == "2":
                print("Marks:", marks)
            elif ch == "3":
                print("Grade:", calculate_grade(avg))
            else:
                print("Result Published!")
                print("Average:", avg)
                print("Grade:", calculate_grade(avg))

        elif ch == "5":
            print("Correction request submitted!")

        elif ch == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
