#вариант 18
import csv
books = []

def add_book():
    print("Добавление новой книги")

    author = input("Введите автора: ").strip()
    title = input("Введите название книги: ").strip()

    while True:
        try:
            year = int(input("Введите год издания: "))

            if year <= 0:
                print("Год должен быть положительным числом.")
                continue

            break

        except ValueError:
            print("Ошибка! Введите целое число.")

    while True:
        try:
            pages = int(input("Введите количество страниц: "))

            if pages <= 0:
                print("Количество страниц должно быть положительным.")
                continue

            break

        except ValueError:
            print("Ошибка! Введите целое число.")

    book = {
        "author": author,
        "title": title,
        "year": year,
        "pages": pages
    }

    books.append(book)
    print("Книга добавлена")

def delete_book():
    print("Удаление книги")
    if not books:
        print("Список книг пуст")
        return

    for i, book in enumerate(books, start=1):
        print(i, book["title"])

    try:
        number = int(input("Введите номер книги для удаления: "))

        if 1 <= number <= len(books):
            deleted_book = books.pop(number - 1)
            print(f"Книга «{deleted_book['title']}» удалена")
        else:
            print("Книги с таким номером нет")

    except ValueError:
        print("Нужно ввести число")
    except EOFError:
        print("Ввод прерван")

def search_book():
    print("Поиск книги")

    title = input("Введите название книги: ").lower()

    found = False

    for book in books:
        if title in book["title"].lower():
            print("Книга найдена:")
            print("Автор:", book["author"])
            print("Название:", book["title"])
            print("Год издания:", book["year"])
            print("Количество страниц:", book["pages"])
            found = True

    if found == False:
        print("Книга не найдена")

def sort_books():
    print("Сортировка книг")
    print("1. По году издания")
    print("2. По количеству страниц")

    choice = input("Выберите способ сортировки: ")

    if choice == "1":
        books.sort(key=lambda book: book["year"])
        print("Книги отсортированы по году издания")

    elif choice == "2":
        books.sort(key=lambda book: book["pages"])
        print("Книги отсортированы по количеству страниц")

    else:
        print("Другого варианта нет")

def filter_books():
    print("Фильтрация книг")
    print("1. По году издания")
    print("2. По количеству страниц")

    while True:
        choice = input("Выберите параметр фильтрации: ")

        if choice in ("1", "2"):
            break

        print("Ошибка! Выберите 1 или 2.")

    while True:
        try:
            if choice == "1":
                value = int(input("Введите год: "))
            else:
                value = int(input("Введите минимальное количество страниц: "))

            if value <= 0:
                print("Введите положительное число.")
                continue

            break

        except ValueError:
            print("Ошибка! Нужно ввести целое число.")

    if choice == "1":
        result = [book for book in books if book["year"] == value]
    else:
        result = [book for book in books if book["pages"] >= value]

    if not result:
        print("Подходящих книг не найдено")
    else:
        print("Результаты фильтрации:")

        for book in result:
            print(
                book["author"], "-", book["title"], "-",
                book["year"], "-", book["pages"], "стр."
            )

def save_books():
    try:
        with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["author", "title", "year", "pages"]
            )

            writer.writeheader()
            writer.writerows(books)

        print("Данные сохранены в файл books.csv")

    except OSError:
        print("Ошибка! Не удалось сохранить файл.")

def load_books(): #из csv
    try:
        with open("books.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            loaded_books = []
            for row in reader:
                year = int(row["year"])
                pages = int(row["pages"])

                if year <= 0 or pages <= 0:
                    raise ValueError

                book = {
                    "author": row["author"],
                    "title": row["title"],
                    "year": year,
                    "pages": pages
                }
                loaded_books.append(book)

            books.clear()
            books.extend(loaded_books)

        print("Данные успешно загружены")

    except FileNotFoundError:
        print("Файл books.csv не найден")
    except (ValueError, KeyError, TypeError):
        print("Ошибка! Файл содержит некорректные данные.")

def show_books():
    print("Список всех книг")

    if not books:
        print("Список книг пуст!")
        return

    for book in books:
        print("Автор:", book["author"])
        print("Название:", book["title"])
        print("Год издания:", book["year"])
        print("Количество страниц:", book["pages"])

def main():
    while True:

        print("1. Добавить книгу")
        print("2. Удалить книгу")
        print("3. Найти книгу")
        print("4. Сортировать книги")
        print("5. Фильтровать книги")
        print("6. Показать все книги")
        print("7. Сохранить данные в CSV")
        print("8. Загрузить данные из CSV")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            delete_book()

        elif choice == "3":
            search_book()

        elif choice == "4":
            sort_books()

        elif choice == "5":
            filter_books()

        elif choice == "6":
            show_books()

        elif choice == "7":
            save_books()

        elif choice == "8":
            load_books()

        elif choice == "0":
            print("Программа завершена")
            break

        else:
            print("Такого действия не существует:(")

if __name__ == "__main__":
    main()
