# Check if a number is prime
num = int(input("Enter the number :"))

# Numbers less than 2 are not prime
if num < 2:
    print("it is not a prime number")
else:
    # Check possible divisors up to the square root of num
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:          # Found a divisor is not prime
            print("it is not a prime number")
            break
    else:                         # No divisor found  then it is prime
        print("it is a prime number")