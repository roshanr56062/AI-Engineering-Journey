
# Day 07 - Python Practice
# AI Engineering Journey

# 1. Sets - Removing duplicates
marks = [80, 90, 80, 70, 90, 60]

unique_marks = set(marks)
print("Unique marks:", unique_marks)


# 2. Sum of numbers
numbers = [10, 20, 30, 40]

total = sum(numbers)
print("Total:", total)


# 3. Calculating average
average = sum(numbers) / len(numbers)
print("Average:", average)


# 4. Functions and return
def calculate(x, y):
    return x + y

result = calculate(10, 20)
print("Result:", result)


# 5. Print vs Return
def greet():
    return "Hello, AI Engineering!"

message = greet()
print(message)
