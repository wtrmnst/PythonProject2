from datetime import date


def century_message(name, age, current_year):
    year_100 = current_year + (100 - age)
    return f"{name}, тебе исполнится 100 лет в {year_100} году"


if __name__ == "__main__":
    user_name = input("Введите ваше имя: ")
    user_age = int(input("Введите ваш возраст: "))
    current_year = date.today().year
    print(century_message(user_name, user_age, current_year))
