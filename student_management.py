print("=====================================")
print("Welcome to Student Management System")
print("=====================================")
while True:
    print("1.Student Information")
    print("2.Check result")
    print("3.Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        print("==========================")
        print("Student Information")
        print("==========================")             
        name=input("Enter your name:")
        rollno = input("Enter Roll Number: ")
        age = int(input("Enter your age: "))
        print("Name       :", name)
        print("Roll Number:", rollno)
        print("Age        :", age)
        print("==========================")
    elif choice==2:
        print("Check result")
        marks=int(input("Enter your marks:"))
        if marks>=90:
            print("Excellent!")
        elif marks>=80:
            print("Very Good!")
        elif marks>=70:
            print("Good!")
        elif marks>=60:
            print("Satisfactory!")
        else:
            print("Fail")
    elif choice==3:
        print("Thank you")
        break
    else:
        print("Invalid choice.")
           