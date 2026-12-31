#                                            LEGB RULE
#===========================================================================================================

#LOCAL SCOPE
# def employee():
#     name = "Praveen"
#     salary = 25000
#     print(name)
#     print(salary)
# employee()

#============================================================================================================
#ENCLOSED SCOPE:A variable defined inside an outer function and accessed inside an inner function.

# def outer():
#     department = "Data Engineering"
#     def inner():
#         print(department)
#     inner()
# outer()

# def department():
#     dept_name = "IT"
#     def employee():
#         employee_name = "Praveen"
#         print(dept_name)
#         print(employee_name)
#     employee()
# department()

#=========================================================================================================================
#GLOBAL SCOPE:A variable declared outside all functions is called a global variable.

# company = "Google"
# def employee():
#     print(company)
# employee()
# print(company)

# company_name = "ABC Technologies"
# def employee1():
#     print(company_name)
# def employee2():
#     print(company_name)
# employee1()
# employee2()
#==============================================================================================================

#BUILT IN FUNCTIONS:Python already provides predefined functions and names that you can use directly.

# numbers = [10, 20, 30, 40]
# print(len(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

#==============================================================================================================
#Company management system:

# company_name = "TCS"
# company_location = "Hyderabad"

# def employee_details():
#     employee_name = "Praveen"

#     print("Employee:", employee_name)
#     print("Company:", company_name)
#     print("Location:", company_location)

# employee_details()

#==================================================================================================================
#you want to modify a global variable inside a function:

# count = 10
# def update_count():
#     global count
#     count = 20
# update_count()
# print(count)

#==============================================================================================================
# The nonlocal keyword is used to modify a variable from an enclosing function:

# def outer():
#     count = 10
#     def inner():
#         nonlocal count
#         count = 20
#     inner()
#     print(count)
# outer()

#===============================================================================================================
# legb rule example:

# company = "Google"              # Global
# def outer_function():
#     department = "Data Engineering"  # Enclosing
#     def inner_function():
#         employee = "Praveen"     # Local
#         print("Employee:", employee)
#         print("Department:", department)
#         print("Company:", company)
#         print("Total characters:", len(employee))

#     inner_function()
# outer_function()

#===========================================================================================================
