print("Hello world")
def avgfunc(numbers):
    total = 0
    for number in numbers:
        total += number
    average = total / len(numbers)
    return average
numbers = [1, 2, 3, 4, 5]
average = avgfunc(numbers)
print(f"The average is {average}")