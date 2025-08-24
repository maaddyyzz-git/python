def is_prime(n):
    isprime = True
    for i in range(2, n):
        if n % i == 0:
            isprime = False
            break
    return isprime

ret = is_prime(4)
if ret :
    print("The number is prime\n")
else:
    print("The number is not prime")