def cartesian_product(*sequences):
    """Возвращает список кортежей декартова произведения последовательностей."""

    if not sequences:
        raise ValueError("Нужно передать хотя бы одну последовательность")

    for sequence in sequences:
        if isinstance(sequence, (str, list, tuple, range)):
            continue
        else:
            raise TypeError("Аргументы должны быть последовательностями")

    result = [()]

    for sequence in sequences:
        new_result = []

        for item in result:
            for element in sequence:
                new_result.append(item + (element,))

        result = new_result

    return result


def example_numbers():
    print("\nПример 1. Две числовые последовательности")
    print(cartesian_product([1, 2], [3, 4]))


def example_string():
    print("\nПример 2. Числа и строка")
    print(cartesian_product((1, 2, 3), "ab"))


def example_three_sequences():
    print("\nПример 3. Три последовательности")
    print(cartesian_product([1, 2], ["a", "b"], [10, 20]))


def example_empty_sequence():
    print("\nПример 4. Пустая последовательность")
    print(cartesian_product([1, 2], []))


def example_error():
    print("\nПример 5. Проверка ошибки")
    try:
        print(cartesian_product([1, 2], 10))
    except (TypeError, ValueError) as error:
        print("Ошибка:", error)


def main():
    while True:
        print("\n===== ДЕКАРТОВО ПРОИЗВЕДЕНИЕ =====")
        print("1. Вычислить произведение")
        print("2. Пример с числами")
        print("3. Пример со строкой")
        print("4. Пример с тремя последовательностями")
        print("5. Пример с пустой последовательностью")
        print("6. Пример обработки ошибки")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            try:
                count = int(input("Сколько последовательностей использовать? "))

                if count < 1:
                    raise ValueError("Количество последовательностей должно быть больше нуля")

                sequences = []

                for i in range(count):
                    text = input(f"Введите элементы последовательности №{i + 1} через пробел: ")
                    sequences.append(text.split())

                result = cartesian_product(*sequences)
                print("Результат:", result)

            except ValueError as error:
                print("Ошибка:", error)
            except TypeError as error:
                print("Ошибка:", error)

        elif choice == "2":
            example_numbers()

        elif choice == "3":
            example_string()

        elif choice == "4":
            example_three_sequences()

        elif choice == "5":
            example_empty_sequence()

        elif choice == "6":
            example_error()

        elif choice == "0":
            print("Программа завершена.")
            break

        else:
            print("Ошибка: такого пункта меню нет.")


main()
