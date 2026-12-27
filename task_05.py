def greet(username):
    return f"Hello, {username}"


if __name__ == "__main__":
    name = input("Enter your name: ")
    print(greet(name))
