def bytes_to_kilobytes(value):
    return value / 1024


def kilobytes_to_bytes(value):
    return value * 1024


if __name__ == "__main__":
    val = float(input("Enter value: "))
    direction = input("Convert to (kb/b): ").strip().lower()
    if direction == "kb":
        print(bytes_to_kilobytes(val))
    elif direction == "b":
        print(kilobytes_to_bytes(val))
