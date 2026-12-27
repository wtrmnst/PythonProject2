def meters_to_centimeters(meters):
    return meters * 100


if __name__ == "__main__":
    m = float(input("Enter distance in meters: "))
    print(f"Distance in centimeters: {meters_to_centimeters(m)}")
