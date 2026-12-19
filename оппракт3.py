#вариант 18
import random

def cartesian_product(*sequences):
    """Вычисляет декартово произведение последовательностей"""

    if not sequences:
        raise ValueError("Нет последовательностей")

    result = [()]

    for sequence in sequences:
        if not isinstance(sequence, (list, tuple, str, range)):  #защита, последовательность - список/кортеж/строка/range
            raise TypeError("Неправильный тип последовательности")

        new_result = []

        for item in result:
            for element in sequence:
                new_result.append(item + (element,))
                if len(new_result) > 10000: #защита
                    raise ValueError("Слишком много результатов")

        result = new_result

    return result

def random_example():

    examples = [  #примеры
        lambda: cartesian_product([1, 2], [3, 4]),
        lambda: cartesian_product([9, 7, 5], "ab"),
        lambda: cartesian_product([1, 2], ["a", "b"], [10, 20])
    ]

    example = random.choice(examples)

    print("Случайный пример:")
    print(example())

def main(): #голова

    while True: #цикл
        print("Вычисление декартово произведения последовательностей")
        print("1. Вычислить произведение")
        print("2. Случайный пример")
        print("3. Проверка ошибки")
        print("0. Выход")

        try: #обработка ошибок
            choice = input("Выберите действие: ")

            if choice == "0":
                break

            elif choice == "1":
                n = input("Количество последовательностей: ")

                if not n.isdigit() or not 1 <= int(n) <= 10:
                    print("Введите число от 1 до 10")
                    continue #возврат к меню

                sequences = []

                for i in range(int(n)): #последовательности

                    text = input(f"Последовательность {i + 1}: ") #нумерация с 1!!

                    sequences.append(text.split())

                print("Результат:", cartesian_product(*sequences))

            elif choice == "2":

                random_example()

            elif choice == "3":

                try: #защита

                    cartesian_product([1, 2], 10)

                except (TypeError, ValueError) as error:

                    print("Обработанная ошибка:", error)

            else:

                print("Нет такого пункта")

        except (ValueError, TypeError, MemoryError) as error:

            print("Ошибка:", error)

        except (EOFError, KeyboardInterrupt): #ctrl+c прерывание

            print("Программа завершена")
            break

        except Exception as error: #перехват остального

            print("Что-то пошло не так")

main()
