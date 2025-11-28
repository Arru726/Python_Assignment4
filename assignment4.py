def is_prime(num):
    if num <=1:
        return False
    for i in range(2, num):
        if num%i == 0:
            return False
    else: 
        return True

def is_armstrong(num):
    digits = str(num)
    count = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** count
    return total == num

    
n = int(input("Enter a number: "))

if is_prime(n):
    print(n, "is a Prime number. ")
else:
    print(n, "is NOT a Prime number")
    

if is_armstrong(n):
    print(n, "is Armstrong number")
else: 
    print(n, "is NOT an Armstrong number ")
    
