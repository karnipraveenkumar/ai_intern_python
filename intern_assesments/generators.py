# def employees(names):
#     for name in names:
#         yield name
# result=employees(["raju","ravi","kiran","kishore","kranthi","ashok"])
# print(next(result))
# print(next(result))
# print(next(result))


# def employee_names():
#     yield "Praveen"
#     yield "Rahul"
#     yield "Ravi"
# result = employee_names()
# print(type(result))
# print(next(result))
# print(next(result))


# def employee_names():
#     yield "Praveen"
#     yield "Rahul"
#     yield "Ravi"
# result = employee_names()
# print(result)


# employees = [
#     "Praveen",
#     "Rahul",
#     "Kishore",
#     "Ravi",
#     "Krishna"
# ]
# def employee_generator(employees):

#     for employee in employees:
#         yield employee
# result = employee_generator(employees)
# for emp in result:
#     print("Processing employee:", emp)


# def read_logs(file_path):
#     with open(file_path, "r") as file:
#         for line in file:
#             yield line
# logs = read_logs("application.log")
# for log in logs:
#     print(log)


# def employee_ids():
#     for emp_id in range(1, 1000001):
#         yield emp_id
# result = employee_ids()
# for emp_id in result:
#     print(emp_id)
#     if emp_id == 5:
#         break

    
# def employee_names():
#     employees = ["Praveen", "Rahul", "Ravi"]
#     for employee in employees:
#         yield employee
# for emp in employee_names():
#     print(emp)


#====================================================================================================================

#Your HR application needs to generate employee IDs one by one.

# def employee_generator():

#     employee_id = 101

#     while employee_id <= 105:

#         yield employee_id

#         employee_id += 1

# employees = employee_generator()

# for emp in employees:
#     print("Employee ID:", emp)

#======================================================================================================

#Imagine you have a file containing 1 million employee records.

# def read_employee_file(filename):

#     with open(filename, "r") as file:

#         for line in file:

#             yield line.strip()

# employees = read_employee_file("employees.txt")
# for employee in employees:

#     print(employee)
#===========================================================================================================

#An e-commerce application receives thousands of transactions.

# def transaction_generator():
#     transactions = [500, 1000, 1500, 2000, 2500]
#     for amount in transactions:
#         yield amount

# transactions = transaction_generator()
# for amount in transactions:
#     if amount > 1000:
#         print("High-value transaction:", amount)
#     else:
#         print("Normal transaction:", amount)

#=================================================================================================================

#Passing a function as an argument

# def addition():
#     return 10 + 20
# def display(func):
#     result = func()
#     print("Result:", result)
# display(addition)

#===============================================================================================================

# Returning a function from another function

# def outer():
#     def inner():
#         print("This is inner function")
#     return inner
# result = outer()
# result()

#==============================================================================================================

