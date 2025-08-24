def fibonacci(n):
    first = 0
    second = 1
    fib_list = [first,second]

    for i in range(n-1):
        third = first + second
        fib_list.append(third)
        first = second
        second = third
    return fib_list


print(fibonacci(5))