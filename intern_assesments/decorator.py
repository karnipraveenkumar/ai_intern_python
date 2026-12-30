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


