# this is the normal function
# def add(a, b):
#     return a + b
# print(add(10, 20))

# this is the lambda expression
# syntax->  lambda arguments: expression

# add = lambda a, b: a + b
# print(add(10, 20))

# square = lambda x: x * x
# print(square(5))


# double = lambda x: x * 2      # here we are passing single parameter
# print(double(10))

# multiply = lambda a, b: a * b
# print(multiply(5, 4))                   # here we are passing 2 parameters


# total = lambda a, b, c: a + b + c        # here we are passing three parameters
# print(total(10, 20, 30))

# here we are using lambda using if else statements

# bonus = lambda salary: "Eligible" if salary > 30000 else "Not Eligible"
# print(bonus(40000))
# print(bonus(25000))

# student marks:
# result = lambda marks: "Pass" if marks >= 35 else "Fail"
# print(result(85))
# print(result(25))

# shoping discount:
# discount = lambda price: price - (price * 0.10)
# print(discount(1000))


# find largest number
# largest = lambda a, b: a if a > b else b
# print(largest(100, 200))


# annual_salary = lambda monthly_salary: monthly_salary * 12
# print(annual_salary(30000))


# bonus = lambda salary: salary * 0.10
# print(bonus(40000))

# eligibility = lambda salary: "Eligible" if salary >= 30000 else "Not Eligible"
# print(eligibility(35000))
# print(eligibility(20000))

# deposit = lambda balance, amount: balance + amount
# print(deposit(10000, 5000))

# withdraw = lambda balance, amount: balance - amount
# print(withdraw(20000, 5000))

# discount = lambda price: price - (price * 0.20)
# print(discount(5000))

# result = lambda marks: "Pass" if marks >= 35 else "Fail"
# print(result(75))
# print(result(25))

# attendance = lambda hours: "Full Day" if hours >= 8 else "Short Day"
# print(attendance(9))
# print(attendance(6))

# validate_email = lambda email: "Valid" if email else "Missing"
# print(validate_email("praveen@gmail.com"))
# print(validate_email(""))

# bonus = lambda *salaries: (
#     "Eligible" if salary >= 30000 else "Not Eligible"
#     for salary in salaries
# )
# result = bonus(31000, 32000, 33000, 29000, 20000)
# print(list(result))