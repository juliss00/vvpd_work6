def validate_key(key):
    """Проверка корректности ключевого слова."""
    if not key:
        raise ValueError("Ключевое слово не может быть пустым.")

    if not key.isascii() or not key.isalpha():
        raise ValueError("Ключ должен содержать только английские буквы.")

    return key.upper()


def encode(plaintext, key):
    """Шифрование текста методом Бофора."""
    key = validate_key(key)

    if not isinstance(plaintext, str):
        raise TypeError("Исходный текст должен быть строкой.")

    result = ""
    key_index = 0

    for char in plaintext:
        if char.isascii() and char.isalpha():
            p = ord(char.upper()) - ord('A')
            k = ord(key[key_index % len(key)]) - ord('A')

            c = (k - p) % 26
            encrypted = chr(c + ord('A'))

            if char.islower():
                encrypted = encrypted.lower()

            result += encrypted
            key_index += 1
        else:
            result += char

    return result


def decode(ciphertext, key):
    """Дешифрование текста методом Бофора."""
    return encode(ciphertext, key)


def main():
    print("Шифр Бофора")

    while True:
        print("\nМеню:")
        print("1. Зашифровать текст")
        print("2. Расшифровать текст")
        print("3. Зашифровать и расшифровать текст")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "0":
            print("\nПрограмма завершена.")
            break

        elif choice in ("1", "2", "3"):
            try:
                text = input("\nВведите текст: ")

                if not text:
                    print("Ошибка: текст не может быть пустым.")
                    continue

                key = input("Введите ключевое слово: ")
                key = validate_key(key)

                if choice == "1":
                    result = encode(text, key)
                    print("\nРезультат шифрования:")
                    print(result)

                elif choice == "2":
                    result = decode(text, key)
                    print("\nРезультат дешифрования:")
                    print(result)

                elif choice == "3":
                    encrypted = encode(text, key)
                    decrypted = decode(encrypted, key)

                    print("\nИсходный текст:", text)
                    print("Зашифрованный текст:", encrypted)
                    print("Расшифрованный текст:", decrypted)

                    if text == decrypted:
                        print("\nПроверка пройдена: тексты совпадают.")
                    else:
                        print("\nОшибка: тексты не совпадают.")

            except ValueError as error:
                print(f"\nОшибка ввода: {error}")

            except TypeError as error:
                print(f"\nОшибка типа данных: {error}")

            except KeyboardInterrupt:
                print("\nВвод прерван пользователем.")

            except Exception as error:
                print(f"\nНепредвиденная ошибка: {error}")

        else:
            print("\nОшибка: выберите пункт от 0 до 3.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nПрограмма остановлена.")