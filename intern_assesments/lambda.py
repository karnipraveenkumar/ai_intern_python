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


students = lambda *names: [student for student in names]
print(students("ramu", "ravi", "kishore"))
