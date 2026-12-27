def echo_number(number):
    return f"Thats the number you entered {number}"


if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print(echo_number(num))
