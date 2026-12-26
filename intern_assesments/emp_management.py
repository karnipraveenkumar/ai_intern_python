employees=["ravi","kishore","kiran","kumar","krishna"]
while True:
    print("\n Employee Management System")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. update Employee")
    print("4. remove employee")
    print("5. search employee")
    print("6. exit")
    choice=int(input("enter the choice:"))
    if choice==1:
        name=input("enter the name:")
        if name in employees:
            print("employeee already exist")
        else:
            employees.append(name)
            print("employee added succesfully")
    elif choice==2:
        print("employees list:")
        for index,employee in enumerate(employees,start=1):
            print(index,employee)
    elif choice==3:
        old_emp=input("enter the employee name:")
        if old_emp in employees:
            new_emp=input("enter the name:")
            index=employees.index(old_emp)
            employees[index]=new_emp
            print("employee updated successfully")
        else:
            print("employee not found")
    elif choice==4:
        name=input("enter the employee:")
        if name in employees:
            employees.remove(name)
            print("employees removed succesfully")
        else:
            print("employee not found")
    elif choice==5:
        name=input("enter the employee:")
        if name in employees:
            print("employeee found")
        else:
            print("employee not found")
    elif choice==6:
        print("existing employee management system")
        break
else:
    print("invalid choice")

