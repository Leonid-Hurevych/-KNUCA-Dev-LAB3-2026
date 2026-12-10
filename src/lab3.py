from collections import defaultdict
from functools import reduce

# Початкові дані про погоду.
# Кожен запис містить дату, температуру, опади та швидкість вітру.
weather_data = [
    {"date": "2026-12-01", "temperature": 4, "precipitation": 2.5, "wind": 12, "city": "Лодзь"},
    {"date": "2026-12-02", "temperature": 2, "precipitation": 0.0, "wind": 8, "city": "Лодзь"},
    {"date": "2026-12-03", "temperature": -1, "precipitation": 1.2, "wind": 18, "city": "Лодзь"},
    {"date": "2026-12-04", "temperature": 3, "precipitation": 4.0, "wind": 22, "city": "Лодзь"},
    {"date": "2026-12-05", "temperature": 6, "precipitation": 0.0, "wind": 10, "city": "Варшава"},
    {"date": "2026-12-06", "temperature": 5, "precipitation": 3.1, "wind": 15, "city": "Варшава"},
    {"date": "2026-12-07", "temperature": 0, "precipitation": 0.8, "wind": 25, "city": "Краків"},
    {"date": "2026-12-08", "temperature": -2, "precipitation": 5.5, "wind": 30, "city": "Краків"},
]


# 1. Базові операції з даними

def add_weather(data, record):
    """Додає новий запис про погоду."""
    data.append(record)
    print("Запис про погоду успішно додано.")


def remove_weather(data, index):
    """Видаляє запис за індексом."""
    if 0 <= index < len(data):
        del data[index]
        print("Запис успішно видалено.")
    else:
        print("Помилка: запису з таким індексом немає.")


def update_weather(data, index, key, value):
    """Оновлює вибране поле запису."""
    allowed_keys = {"date", "temperature", "precipitation", "wind", "city"}
    if not 0 <= index < len(data):
        print("Помилка: запису з таким індексом немає.")
        return
    if key not in allowed_keys:
        print("Невідоме поле.")
        return
    try:
        if key == "temperature":
            value = float(value)
        elif key in ("precipitation", "wind"):
            value = float(value)
        data[index][key] = value
        print("Дані успішно оновлено.")
    except ValueError:
        print("Помилка: для числового поля потрібно ввести число.")


def find_by_city(data, city):
    """Повертає записи для вказаного міста."""
    return list(filter(lambda item: item["city"].lower() == city.lower(), data))


def filter_by_temperature(data, minimum, maximum):
    """Відбирає записи з температурою у вказаному діапазоні."""
    return list(filter(
        lambda item: minimum <= item["temperature"] <= maximum, data
    ))


# 2. Статистичний аналіз

def average_temperature(data):
    """Обчислює середню температуру."""
    temperatures = list(map(lambda item: item["temperature"], data))
    return sum(temperatures) / len(temperatures) if temperatures else 0


def temperature_extremes(data):
    """Повертає мінімальну та максимальну температуру."""
    if not data:
        return None, None
    temperatures = [item["temperature"] for item in data]
    return min(temperatures), max(temperatures)


def total_precipitation(data):
    """Обчислює сумарну кількість опадів."""
    return reduce(
        lambda total, item: total + item["precipitation"], data, 0
    )


def average_wind(data):
    """Обчислює середню швидкість вітру."""
    winds = [item["wind"] for item in data]
    return sum(winds) / len(winds) if winds else 0


# 3. Групування, сортування та словники

def group_by_city(data):
    """Групує записи за містами."""
    grouped = defaultdict(list)
    for item in data:
        grouped[item["city"]].append(item)
    return dict(grouped)


def sort_by_date(data):
    """Повертає записи, відсортовані за датою."""
    return sorted(data, key=lambda item: item["date"])


def city_frequency(data):
    """Створює словник із кількістю записів для кожного міста."""
    frequency = {}
    for item in data:
        city = item["city"]
        frequency[city] = frequency.get(city, 0) + 1
    return frequency


# 4. Операції з множинами

def show_city_set_operations(data):
    """Демонструє об'єднання, перетин і різницю множин міст."""
    first_half = {item["city"] for item in data[:len(data) // 2]}
    second_half = {item["city"] for item in data[len(data) // 2:]}

    print("Міста у першій частині даних:", first_half)
    print("Міста у другій частині даних:", second_half)
    print("Об'єднання множин:", first_half | second_half)
    print("Перетин множин:", first_half & second_half)
    print("Різниця (перша мінус друга):", first_half - second_half)


# 5. Виведення даних

def print_records(data):
    """Виводить список погодних записів."""
    if not data:
        print("Даних не знайдено.")
        return
    for index, item in enumerate(data):
        print(
            f"{index}: дата={item['date']}, місто={item['city']}, "
            f"температура={item['temperature']} °C, "
            f"опади={item['precipitation']} мм, "
            f"вітер={item['wind']} км/год"
        )


def print_menu():
    print("\n===== АНАЛІЗ ПОГОДИ =====")
    print("1. Показати всі записи")
    print("2. Додати запис")
    print("3. Видалити запис")
    print("4. Оновити запис")
    print("5. Знайти записи за містом")
    print("6. Фільтрувати за діапазоном температур")
    print("7. Показати статистику температури")
    print("8. Обчислити суму опадів і середню швидкість вітру")
    print("9. Згрупувати дані за містами")
    print("10. Відсортувати записи за датою")
    print("11. Показати останні 3 записи (зріз списку)")
    print("12. Показати частоту записів за містами")
    print("13. Продемонструвати операції з множинами")
    print("0. Вийти")


def read_number(prompt):
    """Безпечно зчитує число з консолі."""
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Введіть коректне число.")


def main():
    while True:
        print_menu()
        choice = input("Оберіть пункт меню: ").strip()

        if choice == "1":
            print_records(weather_data)

        elif choice == "2":
            date = input("Дата (YYYY-MM-DD): ").strip()
            city = input("Місто: ").strip()
            temperature = read_number("Температура (°C): ")
            precipitation = read_number("Опади (мм): ")
            wind = read_number("Швидкість вітру (км/год): ")
            add_weather(weather_data, {
                "date": date,
                "temperature": temperature,
                "precipitation": precipitation,
                "wind": wind,
                "city": city
            })

        elif choice == "3":
            try:
                index = int(input("Індекс запису для видалення: "))
                remove_weather(weather_data, index)
            except ValueError:
                print("Індекс має бути цілим числом.")

        elif choice == "4":
            try:
                index = int(input("Індекс запису для оновлення: "))
                key = input(
                    "Поле (date/temperature/precipitation/wind/city): "
                ).strip()
                value = input("Нове значення: ").strip()
                update_weather(weather_data, index, key, value)
            except ValueError:
                print("Індекс має бути цілим числом.")

        elif choice == "5":
            city = input("Введіть назву міста: ").strip()
            print_records(find_by_city(weather_data, city))

        elif choice == "6":
            minimum = read_number("Мінімальна температура: ")
            maximum = read_number("Максимальна температура: ")
            if minimum > maximum:
                print("Мінімум не може бути більшим за максимум.")
            else:
                print_records(filter_by_temperature(
                    weather_data, minimum, maximum
                ))

        elif choice == "7":
            minimum, maximum = temperature_extremes(weather_data)
            if minimum is None:
                print("Немає даних для аналізу.")
            else:
                print(f"Середня температура: {average_temperature(weather_data):.2f} °C")
                print(f"Мінімальна температура: {minimum} °C")
                print(f"Максимальна температура: {maximum} °C")

        elif choice == "8":
            print(f"Загальна кількість опадів: {total_precipitation(weather_data):.2f} мм")
            print(f"Середня швидкість вітру: {average_wind(weather_data):.2f} км/год")

        elif choice == "9":
            for city, records in group_by_city(weather_data).items():
                print(f"\n{city}:")
                print_records(records)

        elif choice == "10":
            print_records(sort_by_date(weather_data))

        elif choice == "11":
            print("Останні три записи:")
            print_records(sort_by_date(weather_data)[-3:])

        elif choice == "12":
            print("Кількість записів за містами:")
            for city, count in city_frequency(weather_data).items():
                print(f"{city}: {count}")

        elif choice == "13":
            show_city_set_operations(weather_data)

        elif choice == "0":
            print("Роботу програми завершено.")
            break

        else:
            print("Невірний пункт меню. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
