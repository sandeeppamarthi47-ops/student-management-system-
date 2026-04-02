students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. remove Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        name = input("Enter name: ")
        marks = input("Enter marks: ")
        students.append((name, marks))
        print("record saved")

    elif choice == '2':
        print("Student List:")
        for s in students:
            print("Name:", s[0], "| Marks:", s[1])

    elif choice == '3':
        name = input("Enter name to remove: ")
        for s in students:
            if s[0] == name:
                students.remove(s)
                print("removed!")
                break   

    elif choice == '4':
        break

    else:
        print("Invalid choice")