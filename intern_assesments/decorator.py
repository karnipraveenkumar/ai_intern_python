# def greet():
#     print("Hello, team!")
 
# # The wrapper (decorator)
# def add_banner(original_func):
#     def wrapper():
#         print("***** START *****")
#         original_func()          # Runs greet()
#         print("***** END *****")
#     return wrapper
 
# # Manually wrap greet
# greet = add_banner(greet)
# greet()

#==================================================================================================================


# def login_required(func):
#     def wrapper():
#         is_logged_in = True
#         if is_logged_in:
#             print("User logged in successfully")
#             func()
#         else:
#             print("Please login first")
#     return wrapper
# @login_required
# def dashboard():
#     print("Welcome to Dashboard")
# dashboard()

#============================================================================================================

# #simple example function for understanding

# def greet():
#     print("Hello Praveen")

# # Store function in a variable
# message = greet

# # Execute using variable
# message()

#=============================================================================================================

#Passing a function as an argument

# def addition():
#     return 10 + 20
# def display(func):
#     result = func()
#     print("Result:", result)
# display(addition)

#====================================================================================================================

# Returning a function from another function

# def outer():
#     def inner():
#         print("This is inner function")
#     return inner
# result = outer()
# result()

#==============================================================================================================

# Nested functions

# def outer():
#     print("Outer function started")
#     def inner():
#         print("Inner function executed")
#     inner()
#     print("Outer function completed")
# outer()

#=============================================================================================================

#Passing a function as an argument

# def addition():
#     return 10 + 20
# def display(func):
#     result = func()
#     print("Result:", result)
# display(addition)

#===============================================================================================================

#Before allowing a user to access a dashboard, check whether the user is logged in.

# def login_required(func):
#     def wrapper():
#         print("Checking login...")
#         is_logged_in = True
#         if is_logged_in:
#             func()
#         else:
#             print("Please login first!")
#     return wrapper
# @login_required
# def dashboard():
#     print("Welcome to Dashboard")
# dashboard()

#==============================================================================================================

