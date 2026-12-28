# employees=["ravi","kishore","kiran","kumar","krishna"]
# while True:
#     print("\n Employee Management System")
#     print("1. Add Employee")
#     print("2. View Employees")
#     print("3. update Employee")
#     print("4. remove employee")
#     print("5. search employee")
#     print("6. exit")
#     choice=int(input("enter the choice:"))
#     if choice==1:
#         name=input("enter the name:")
#         if name in employees:
#             print("employeee already exist")
#         else:
#             employees.append(name)
#             print("employee added succesfully")
#     elif choice==2:
#         print("employees list:")
#         for index,employee in enumerate(employees,start=1):
#             print(index,employee)
#     elif choice==3:
#         old_emp=input("enter the employee name:")
#         if old_emp in employees:
#             new_emp=input("enter the name:")
#             index=employees.index(old_emp)
#             employees[index]=new_emp
#             print("employee updated successfully")
#         else:
#             print("employee not found")
#     elif choice==4:
#         name=input("enter the employee:")
#         if name in employees:
#             employees.remove(name)
#             print("employees removed succesfully")
#         else:
#             print("employee not found")
#     elif choice==5:
#         name=input("enter the employee:")
#         if name in employees:
#             print("employeee found")
#         else:
#             print("employee not found")
#     elif choice==6:
#         print("existing employee management system")
#         break
# else:
#     print("invalid choice")

#========================================================================================================================
#                                           using dict employee management system


employees = {
    101: {
        "name": "Praveen",
        "age": 22,
        "department": "IT",
        "salary": 30000
    },
    102: {
        "name": "Rahul",
        "age": 24,
        "department": "HR",
        "salary": 35000
    }
}


while True:

    print("\n====== EMPLOYEE MANAGEMENT SYSTEM ======")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Employee
    if choice == "1":

        emp_id = int(input("Enter Employee ID: "))

        if emp_id in employees:
            print("Employee ID already exists!")

        else:
            name = input("Enter Employee Name: ")
            age = int(input("Enter Employee Age: "))
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))

            employees[emp_id] = {
                "name": name,
                "age": age,
                "department": department,
                "salary": salary
            }

            print("Employee added successfully!")

    # 2. View All Employees
    elif choice == "2":

        if not employees:
            print("No employees available!")

        else:
            for emp_id, details in employees.items():
                print("\nEmployee ID:", emp_id)

                for key, value in details.items():
                    print(key, ":", value)

    # 3. Search Employee
    elif choice == "3":

        emp_id = int(input("Enter Employee ID to search: "))

        if emp_id in employees:
            print("Employee Found!")
            print("ID:", emp_id)

            for key, value in employees[emp_id].items():
                print(key, ":", value)

        else:
            print("Employee not found!")

    # 4. Update Employee
    elif choice == "4":

        emp_id = int(input("Enter Employee ID to update: "))

        if emp_id in employees:

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Department")
            print("4. Update Salary")

            update_choice = input("Choose field: ")

            if update_choice == "1":
                employees[emp_id]["name"] = input("Enter new name: ")

            elif update_choice == "2":
                employees[emp_id]["age"] = int(input("Enter new age: "))

            elif update_choice == "3":
                employees[emp_id]["department"] = input("Enter new department: ")

            elif update_choice == "4":
                employees[emp_id]["salary"] = float(input("Enter new salary: "))

            else:
                print("Invalid update choice!")
                continue

            print("Employee updated successfully!")

        else:
            print("Employee not found!")

    # 5. Delete Employee
    elif choice == "5":

        emp_id = int(input("Enter Employee ID to delete: "))

        if emp_id in employees:
            removed = employees.pop(emp_id)
            print("Deleted Employee:", removed)

        else:
            print("Employee not found!")

    # 6. Exit
    elif choice == "6":

        print("Thank you for using Employee Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
