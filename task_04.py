def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b


if __name__ == "__main__":
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    x, y = swap(x, y)
    print(x, y)
