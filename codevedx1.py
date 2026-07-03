students={}
while True:
    print("\nStudent Management System")
    print("1.Add Student")
    print("2.View Student")
    print("3.search Student")
    print("4.Update Student")
    print("5.Delete Student")
    print("6.Exit")

    choice=input("Enter choice:")
    if choice=="1":
        rollno=input("Enter a rollno:")
        name=input("Enter a Name:")
        age = input("Enter Age:")
        dept=input("Enter Department:")

        students[rollno]={
            "name":name,
            "age":age,
            "dept":dept
        }
        print("Student Added")
    elif choice=="2":
        if len(students)==0:
            print("No Records")
        else:
            for rollno in students:
                print("\nRoll No:",rollno)
                print("Name :",students[rollno]["name"])
                print("Age : ",students[rollno]["age"])
                print("Dept :",students[rollno]["dept"])

    elif choice=="3":
        rollno=input("Enter a Roll No:")
        if rollno in students:
            print("Name:",students[rollno]["name"])
            print("Age:",student[rollno]["age"])
            print("Dept:",students[rollno]["dept"])
        else:
            print("Students Not Found")
    elif choice=="4":
        rollno=input("Enter a Roll No:")
        if rollno in students:
            students[roll]["name"]=input("Enter New Name:")
            students[roll]["age"]=input("Enter New Age:")
            students[roll]["dept"]=input("Enter New Department:")
            print("Record Updated")
        else:
                print("Student Not Found")
    elif choice=="5":
        rollno=input("Enter Roll no:")
        if rollno in students:
            del students[rollno]
            print("Record Deleted")
        else:
            print("Student Not Found")
    elif choice=="6":
        print("Program Ended")
        break
    else:
        print("Invalid Choice")
