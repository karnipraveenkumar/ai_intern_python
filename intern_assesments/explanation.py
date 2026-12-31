# books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)

# bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)

# print(bookmark)
# print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
# print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)
# print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# print(next(bookmark))   # Nothing left! Raises StopIteration
# print(bookmark)

#=======================================================================================================================



# def make_numbers():
#     print("  [Step A] Function woke up! Preparing 1...")
#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")
#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")
#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!
# gen = make_numbers()
# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES
# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES
# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES
# print("Got:", next(gen))



# List Comprehension — EAGER (builds ALL items right now, uses lots of RAM)
# squares_list = [x * x for x in range(1_000_000)]
# print(squares_list)
 
# Generator Expression — LAZY (does NOT calculate anything yet, uses ~200 bytes)
# squares_gen = (x * x for x in range(1_000_000))


# import sys
 
# # List Comprehension (Eager — builds all 1,000,000 items in RAM immediately)
# list_comp = [x * x for x in range(1_000_000)]
 
# # Generator Expression (Lazy — builds a tiny recipe object, ~200 bytes!)
# gen_expr = (x * x for x in range(1_000_000))
 
# print("List size (bytes):", sys.getsizeof(list_comp))  # ~8,448,728 bytes (~8.4 MB)
# print("Gen size  (bytes):", sys.getsizeof(gen_expr))   # ~200 bytes!