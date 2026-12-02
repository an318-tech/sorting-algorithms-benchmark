def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print("Числа Фибоначчи 0..10:", [fibonacci(i) for i in range(11)])
    print("fibonacci(5) =", fibonacci(5))
