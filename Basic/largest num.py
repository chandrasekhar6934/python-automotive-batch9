
# Find the largest number in a list using a for loop

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

if not numbers:
    print("No numbers entered")
else:
    largest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
    print("Largest number:", largest)