
import json

try:
    with open("student_records.json", "r") as file:
        records = json.load(file)

except FileNotFoundError:
    records = {}

print("---------Student Management System---------")

while True:

    print("\n1. Add Student Record")
    print("2. View All Student Records")
    print("3. Search Student Record")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Calculate Student Results")
    print("7. Display Topper")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice (1-8): "))

    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == 1:

        sid = input("Enter Student ID: ")

        if sid in records:
            print("Student ID already exists!")
            continue

        sname = input("Enter Student Name: ")
        sdept = input("Enter Student Department: ")

        marks = []

        for i in range(5):
            smarks = float(input(f"Enter marks for subject {i+1}: "))
            marks.append(smarks)

        records[sid] = {
            "name": sname,
            "department": sdept,
            "marks": marks
        }

        with open("student_records.json", "w") as file:
            json.dump(records, file, indent=4)

        print("Student Record Added Successfully!")

    elif choice == 2:

        if not records:
            print("No records found.")

        else:
            for sid, record in records.items():

                print(f"\nStudent ID: {sid}")
                print(f"Student Name: {record['name']}")
                print(f"Student Department: {record['department']}")
                print(f"Student Marks: {record['marks']}")

    elif choice == 3:

        sid = input("Enter Student ID to search: ")

        if sid in records:
            record = records[sid]

            print(f"Student ID: {sid}")
            print(f"Student Name: {record['name']}")
            print(f"Student Department: {record['department']}")
            print(f"Student Marks: {record['marks']}")

        else:
            print("Student ID not found.")

    elif choice == 4:

        sid = input("Enter Student ID to update: ")

        if sid in records:

            sname = input("Enter new Student Name: ")
            sdept = input("Enter new Student Department: ")

            marks = []

            for i in range(5):
                smarks = float(input(f"Enter new marks for subject {i+1}: "))
                marks.append(smarks)

            records[sid] = {
                "name": sname,
                "department": sdept,
                "marks": marks
            }

            with open("student_records.json", "w") as file:
                json.dump(records, file, indent=4)

            print("Student Record Updated Successfully!")

        else:
            print("Student ID not found.")

    elif choice == 5:

        sid = input("Enter Student ID to delete: ")

        if sid in records:

            del records[sid]

            with open("student_records.json", "w") as file:
                json.dump(records, file, indent=4)

            print("Student Record Deleted Successfully!")

        else:
            print("Student ID not found.")

    elif choice == 6:

        sid = input("Enter Student ID to calculate result: ")

        if sid in records:

            record = records[sid]

            total = sum(record["marks"])
            average = total / len(record["marks"])

            print(f"Total Marks: {total}")
            print(f"Average Marks: {average:.2f}")

            if average >= 90:
                grade = "A"
            elif average >= 80:
                grade = "B"
            elif average >= 70:
                grade = "C"
            elif average >= 60:
                grade = "D"
            else:
                grade = "F"

            print(f"Grade: {grade}")

        else:
            print("Student ID not found.")

    elif choice == 7:

        if not records:
            print("No records found.")

        else:

            topper_id = None
            topper_average = -1

            for sid, record in records.items():

                total = sum(record["marks"])
                average = total / len(record["marks"])

                if average > topper_average:
                    topper_average = average
                    topper_id = sid

            topper_record = records[topper_id]

            print("\n---------CLASS TOPPER---------")
            print(f"Student ID: {topper_id}")
            print(f"Student Name: {topper_record['name']}")
            print(f"Student Department: {topper_record['department']}")
            print(f"Student Marks: {topper_record['marks']}")
            print(f"Topper Average: {topper_average:.2f}")

    elif choice == 8:

        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 8.")
