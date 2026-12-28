# Python Comprehensions are a simple and powerful way to create new collections (lists, dictionaries, sets) using existing collections in a single line of code.
# Instead of writing multiple lines using for loops, we can write shorter and cleaner code using comprehensions.

#without comprehension:
# numbers = [1, 2, 3, 4, 5]
# squares = []
# for num in numbers:
#     squares.append(num ** 2)
# print(squares)

#with comprehension:
# numbers = [1, 2, 3, 4, 5]
# squares = [num ** 2 for num in numbers]
# print(squares)

# Types of comprehensions in Python
# There are four important types:
# 1. List Comprehension
# 2. Dictionary Comprehension
# 3. Set Comprehension
# 4. Generator Comprehension

#==================================================================================================================
#                                        LIST COMPREHENSION

# list comprehension: List comprehension is used to create a new list from an existing iterable. 

# 1.square the numbers:
# nums=[1,2,3,4,5,6,7,8]
# squares=[x**2 for x in nums]
# print(squares)

# 2.Find even numbers:
# nums=[1,2,3,4,5,6,7,8,9]
# even_nums=[i for i in nums if i%2==0]
# print(even_nums)

# 3.Replace negative values:
# sales = [100, -20, 300, -50, 200]
# new_sales=[0 if sale<=0 else sale for sale in sales]
# print(new_sales)

# 4.Flatten a matrix:
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# new_matrix=[]
# for row in matrix:
#   for num in row:
#     new_matrix.append(num)
# print(new_matrix)

# new_matrix=[num for row in matrix for num  in row]
# print(new_matrix)

# 5.Extract all vowels
# text = "data engineering"
# expected=[ch for ch in text if ch in "aeiou"]
# print(expected)

# 6.Create a dictionary
# students = ["Praveen", "Raju", "Kiran", "Suresh"]
# result={name:len(name) for name in students}
# print(result)

# 6.Find common elements:
# dept_1 = [101, 102, 103, 104]
# dept_2 = [103, 104, 105, 106]
# union_list=[id for id in dept_1 if id in dept_2]
# print(union_list)

# 7.Data cleaning:
# customer_data = ["Praveen", None, "Raju", "", "Kiran", None]
# cleaned_data=[name for name in customer_data if name!=None and name!=""]
# print(cleaned_data)

# 8.Transaction filtering:
# transactions = [1000, 6000, 2500, 8000, 12000, 3000]
# sales=[amount for amount in transactions if amount>5000]
# print(sales)

# 9.Extract valid records:
# ages = [15, 22, 17, 30, 45, 12, 25]
# valid_records=[age for age in ages if age>=18]
# print(valid_records)

# 10.Convert raw data into dictionaries:
# employee_ids = [101, 102, 103]
# employee_names = ["Praveen", "Raju", "Kiran"]
# employees={emp_id:name for emp_id,name in zip(employee_ids,employee_names)}
# print(employees)

# 11.Extract long names:
# names = ["Ravi", "Praveen", "Kiran", "Suresh", "Anil"]
# updated=[name for name in names if len(name)>5]
# print(updated)


# 12.E-commerce order filtering
# orders = [
#     {"order_id": 101, "amount": 2500, "status": "delivered"},
#     {"order_id": 102, "amount": 1500, "status": "pending"},
#     {"order_id": 103, "amount": 4500, "status": "delivered"},
#     {"order_id": 104, "amount": 3000, "status": "cancelled"},
#     {"order_id": 105, "amount": 5000, "status": "delivered"}
# ]
# status_check = [order["order_id"] for order in orders if order["status"] == "delivered"]
# print(status_check)


# 13.Data cleaning in a company:
# emails = [
#     "praveen@gmail.com",
#     None,
#     "",
#     "raju@yahoo.com",
#     "   ",
#     "kiran@gmail.com",
#     None
# ]
# updated=[email for email in emails if email is not None and email.strip()]
# print(updated)

#===================================================================================================================
#                                              Dictionary comprehension

# 1.Employee salary management:
employees = {
    "Praveen": 25000,
    "Raju": 35000,
    "Kiran": 45000,
    "Anil": 20000,
    "Suresh": 50000
}

# print(employees["Praveen"])
# print(employees.keys())   # it gives the employees keys()
# print(employees.values())    #it gives the employees values()
# print(employees.items())       # it gives the key,values ()

# for name, salary in employees.items():
#     print(name, salary)                        # here performing the for loop iteration


# updated = {
#     name: (salary * 10/100)+salary                       # dict comprehension
#     for name, salary in employees.items()
# }
# print(updated)

# updated = {
#     name:salary                       # dict comprehension
#     for name, salary in employees.items()
# }
# print(updated)


# 2.A retail company maintains product stock.
# products = {
#     "Laptop": 10,
#     "Mobile": 25,
#     "Keyboard": 0,
#     "Mouse": 15,
#     "Monitor": 3
# }
# available = {
#     name: stock
#     for name, stock in products.items()
#     if stock > 0
# }
# print(available)



# 3.A company has employee IDs and salaries. You need to find employees earning more than ₹30,000 and create a new dictionary.
# employees = {
#     101: 25000,
#     102: 35000,
#     103: 45000,
#     104: 20000,
#     105: 50000
# }
# high_salary = {
#     emp_id: salary
#     for emp_id, salary in employees.items()
#     if salary > 30000
# }
# print(high_salary)


# 4.You receive customer data containing empty values. You want to keep only valid records.
# customers = {
#     "name": "Praveen",
#     "email": "praveen@gmail.com",
#     "phone": "",
#     "city": None,
#     "age": 22
# }
# clean_data = {
#     key: value
#     for key, value in customers.items()
#     if value is not None and value != ""
# }
# print(clean_data)

#=================================================================================================================
#                                        Set comprehension
# 1.An e-commerce website receives customer IDs multiple times. You need only unique IDs.

# customer_ids = [101, 102, 103, 101, 104, 102, 105]
# unique_ids = {id for id in customer_ids}
# print(unique_ids)

# # 2.Employees have different skills. HR wants to know all available skills without duplicates.
# # employee_skills = [
# #     "Python",
# #     "SQL",
# #     "Java",
# #     "Python",
# #     "SQL",
# #     "PySpark",
# #     "Java"
# # ]
# updated_list=[]
# # unique_skills = {skill for skill in employee_skills}
# # print(unique_skills)

# 3.You receive customer data containing empty values. You want to keep only valid records.
# customers = {
#     "name": "Praveen",
#     "email": "praveen@gmail.com",
#     "phone": "",
#     "city": None,
#     "age": 22
# }
# clean_data = {
#     key: value
#     for key, value in customers.items()
#     if value is not None and value != ""
# }
# print(clean_data)


#LIST comprehension
# salaries = [25000, 35000, 45000, 20000, 60000]
# high_salaries = [salary for salary in salaries if salary > 30000]
# print(high_salaries)

# dict:

# employees = {
#     "Praveen": 25000,
#     "Rahul": 40000,
#     "Kiran": 35000,
#     "Suresh": 20000
# }
# high_salary = {
#     name: salary
#     for name, salary in employees.items()
#     if salary > 30000
# }
# print(high_salary)

# set :
# customers = [
#     "Praveen",
#     "Rahul",
#     "Praveen",
#     "Kiran",
#     "Rahul",
#     "Suresh"
# ]
# unique_customers = {name for name in customers}
# print(unique_customers)




