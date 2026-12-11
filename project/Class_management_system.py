def add_student():
    f1 = open("student.txt", "at")
    r = int(input("Give rollno: "))
    n = input("Give name: ")
    m = int(input("Give marks: "))
    f1.write(str(r) + "\n")
    f1.write(n + "\n")
    f1.write(str(m) + "\n")
    f1.close()
    print("Student added")
def search_student():
    f2 = open("student.txt", "rt")
    choice = input("1. Rollno  2. Name: ")
    value = input("Enter rollno or name: ")
    found = 0
    r = f2.readline()
    while r:
        n = f2.readline()
        m = f2.readline()
        if choice == "1" and r.strip() == value:
            print("Rollno:", r.strip())
            print("Name:", n.strip())
            print("Marks:", m.strip())
            found = 1
        elif choice == "2" and n.strip() == value:
            print("Rollno:", r.strip())
            print("Name:", n.strip())
            print("Marks:", m.strip())
            found = 1
        r = f2.readline()
    f2.close()
    if found == 0:
        print("Student not found")
def modify_student():
    f3 = open("student.txt", "rt")
    f4 = open("temp.txt", "wt")
    value = input("Enter rollno to modify: ")
    found = 0
    r = f3.readline()
    while r:
        if r.strip() == value:
            print("Student found")
            n = input("Enter new name: ")
            m = input("Enter new marks: ")
            found = 1
            f4.write(r)
            f4.write(n + "\n")
            f4.write(m + "\n")
            f3.readline()
            f3.readline()
        else:
            f4.write(r)
            f4.write(f3.readline())
            f4.write(f3.readline())
        r = f3.readline()
    f3.close()
    f4.close()

    f3 = open("temp.txt", "rt")
    f4 = open("student.txt", "wt")
    line = f3.readline()
    while line:
        f4.write(line)
        line = f3.readline()
    f3.close()
    f4.close()

    if found == 0:
        print("Rollno not found")
    else:
        print("Student modified")
def delete_student():
    f5 = open("student.txt", "rt")
    f6 = open("temp.txt", "wt")
    value = input("Enter rollno to delete: ")
    found = 0
    r = f5.readline()
    while r:
        n = f5.readline()
        m = f5.readline()
        if r.strip() == value:
            found = 1
        else:
            f6.write(r)
            f6.write(n)
            f6.write(m)
        r = f5.readline()
    f5.close()
    f6.close()

    f5 = open("temp.txt", "rt")
    f6 = open("student.txt", "wt")
    l = f5.readline()
    while l:
        f6.write(l)
        l = f5.readline()
    f5.close()
    f6.close()

    if found == 0:
        print("Rollno not found")
    else:
        print("Student deleted")
def add_result():
    f7 = open("result.txt", "at")
    r = int(input("Give rollno: "))
    m = int(input("Give result marks: "))
    f7.write(str(r) + "\n")
    f7.write(str(m) + "\n")
    f7.close()
    print("Result added")    
def search_result():
    f8 = open("result.txt", "rt")
    value = input("Give rollno to search: ")
    found = 0
    r = f8.readline()
    while r:
        m = f8.readline()
        if r.strip() == value:
            print("Rollno:", r, end="")
            print("Result:", m, end="")
            found = 1
        
        r = f8.readline()
        f8.close()
        
        if found == 0:
            print("Result not found")
        
def add_class():
    f9 = open("class.txt", "at")
    r = int(input("Give class ID : "))
    n = input("Give class name: ")
    m = int(input("Give class section: "))
    f9.write(str(r) + "\n")
    f9.write(n + "\n")
    f9.write(str(m) + "\n")
    f9.close()
    print("Class record added")
def display_class():
    f10 = open("class.txt", "rt")
    l7 = f10.readline()
    while l7:
        print(l7, end="")
        l7 = f10.readline()
    f10.close()
def modify_class():
        f11 = open("class.txt", "rt")
        f12 = open("temp.txt", "wt")
    
        value = input("Give class ID to modify: ")
        found = 0
    
        r = f11.readline()
    
        while r:
            n = f11.readline()
            s = f11.readline()
    
            if r.strip() == value:
                print("Class found")
                n = input("Give new class name: ")
                s = input("Give new section: ")
                found = 1
    
            f12.write(r)
            f12.write(n)
            f12.write(s)
    
            r = f11.readline()
    
        f11.close()
        f12.close()
    
        f11 = open("temp.txt", "rt")
        f12 = open("class.txt", "wt")
    
        l = f11.readline()
        while l:
            f12.write(l)
            l = f11.readline()
    
        f11.close()
        f12.close()
    
        if found == 0:
            print("Class not found")
        else:
            print("Class modified")
def delete_class():
    f15 = open("class.txt", "rt")
    f16 = open("temp.txt", "wt")
    value = input("Give class ID to delete: ").strip()
    found = 0
    r = f15.readline()
    while r:
        n = f15.readline()
        m = f15.readline()
        if r.strip() == value:
            found = 1
        else:
            f16.write(r)
            f16.write(n)
            f16.write(m)
        r = f15.readline()
    f15.close()
    f16.close()

    f15 = open("temp.txt", "rt")
    f16 = open("class.txt", "wt")
    l = f16.readline()
    while l:
        f15.write(l)
        l = f16.readline()
    f15.close()
    f16.close()
    if found == 0:
        print("Class not found")
    else:
        print("Class deleted")
# --- COMPLETE MENU ---
while True:
    print("\n--- MAIN MENU ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Modify Student")
    print("4. Delete Student")
    print("5. Add Result")
    print("6. Search Result")
    print("7. Add Class")
    print("8. Display Class")
    print("9. Modify Class")
    print("10. Delete Class")
    print("11. Exit")
    choice = input("Enter your choice (1-11): ").strip()
    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        modify_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        add_result()
    elif choice == "6":
        search_result()
    elif choice == "7":
        add_class()
    elif choice == "8":
        display_class()
    elif choice == "9":
        modify_class()
    elif choice == "10":
        delete_class()
    elif choice == "11":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again.")
