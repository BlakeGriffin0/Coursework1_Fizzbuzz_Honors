#Author - Blake Griffin

import math
print ("HW2-2H - FizzBuzz+")
print ("Solution by Blake Griffin")
print (" ")
print ("\tPlease input 2 values between 100 and 5000 where the first number is less than the second number. The difference between both numbers cannot exceed 100.")

#check to see the values are numbers and in range \ input validation loop.

while True:
    try:
        start = int(input("\tPlease input the first number between 100 and 5000: "))
        end = int(input("\tEnter the second number between 100 and 5000:"))
        
        if not (100 <= start <= 5000):
            print("\tFirst number must be between 100 and 5000. Please try again.")
            continue
        if not (100 <= end <= 5000):
            print("\tSecond number must be between 100 and 5000. Please try again.")
            continue
        if start >= end:
            print("\tThe first value must be less than the second value. Please Try again.")
            continue
        if (end - start) > 100:
            print("\tThe difference between the two numbers cannot exceed 100. Please Try again.")
            continue
        break 
    
    #all initial conditions are met, so the loop will break here. If not, it will continue to ask for input until all conditions are met.
    
    except ValueError:
        print("\tInvalid input. Please enter numeric values only.")

#defining the function to later call in the prime number section of this program for honors supplement.

def prime(num):
    if num < 2:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

def first_n_primes(n15):
    primes = []
    candidate = 2
    while len(primes) < n15:
            if prime(candidate):
               primes.append(candidate)
            candidate += 1
    return primes
     

#portion that cycles through the range of numbers between the first and second numbers and checks for divisibility by 3 and 5 etc.

for n in range(start, end + 1):
    divisible_by_3 = (n % 3 == 0)
    divisible_by_5 = (n % 5 == 0)

    if divisible_by_3 and not divisible_by_5:
        print(f"\t{n} is only evenly divisible by 3.")
        cube_root = math.pow(n, 1/3)
        print(f"\tThe cube root of {n} is: {cube_root:.2f}")

    elif divisible_by_5 and not divisible_by_3:
        log_value = math.log10(n)
        print(f"\t{n} is only evenly divisible by 5.")
        print(f"\tThe base-10 logarithm of {n} is: {log_value:.2f}")

    elif divisible_by_3 and divisible_by_5:
        print(f"\t{n} is divisible by 3 and 5.")
        n15 = n / 15
        print(f"\t{n} divided by 15 is: {n15:.2f}")
        primes_list = first_n_primes(n15)
        print(f"\tThe first {n15} prime numbers are:")
        print(f"\t{primes_list}")
    elif not divisible_by_3 and not divisible_by_5:
        print(f"\t{n} is not divisible by 3 or 5.")
        print(f"\t***{n} is a lonely number***.")
print ("HW-2H Complete.")
