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