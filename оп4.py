#вариант 18
import csv
books = []

def add_book():
    print("Добавление новой книги")

    author = input("Введите автора: ")
    title = input("Введите название книги: ")

    try:
        year = int(input("Введите год издания: "))
        pages = int(input("Введите количество страниц: "))
        if pages < 1:
            print("Ошибка. Введите число страниц")
        if year < 1:
            print("Ошибка. Введите год издания")

    except ValueError:
        print("Ошибка. Нужно вводить числа")
        return
    except EOFError:
        print("Ввод прерван")
        return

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

    if len(books) == 0:
        print("Список книг пуст")
        return

    for i in range(len(books)):
        print(i + 1, books[i]["title"])

    try:
        number = int(input("Введите номер книги для удаления: "))
    except ValueError:
        print("Ошибка. Нужно ввести число")
        return
    except EOFError:
        print("Ввод прерван")
        return

    try:
        if 1 <= number <= len(books):
            deleted_book = books.pop(number - 1)
            print("Книга", deleted_book["title"], "удалена")
        else:
            print("Неверный номер")
    except IndexError:
        print("Ошибка. Книги с таким номером нет")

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

    try:
        if choice == "1":
            books.sort(key=lambda book: book["year"])
            print("Книги отсортированы по году издания")

        elif choice == "2":
            books.sort(key=lambda book: book["pages"])
            print("Книги отсортированы по количеству страниц")

        else:
            print("Другого варианта нет")

    except (KeyError, TypeError):
        print("Ошибка при сортировке книг")

def filter_books():
    print("Фильтрация книг")
    print("1. По году издания")
    print("2. По количеству страниц")

    choice = input("Выберите параметр фильтрации: ")

    try:
        if choice == "1":
            year = int(input("Введите год: "))

            result = []

            for book in books:
                if book["year"] == year:
                    result.append(book)

        elif choice == "2":
            pages = int(input("Введите минимальное количество страниц: "))

            result = []

            for book in books:
                if book["pages"] >= pages: #чтоб точно не меньше указанного
                    result.append(book)

        else:
            print("Другого варианта нет")
            return

    except ValueError:
        print("Ошибка! Нужно вводить число")
        return
    except (KeyError, TypeError):
        print("Ошибка при фильтрации книг")
        return
    except EOFError:
        print("Ввод прерван")
        return

    if len(result) == 0:
        print("Подходящих книг не найдено")

    else:
        print("Результаты фильтрации:")

        for book in result:
            print(
                book["author"],
                "-",
                book["title"],
                "-",
                book["year"],
                "-",
                book["pages"],
                "стр."
            )

def save_books(): #в csv
    try:
        with open("books.csv", "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file,fieldnames=["author", "title", "year", "pages"])

            writer.writeheader() #столбцы

            writer.writerows(books) #все книги
        print("Данные сохранены в файл books.csv")

    except PermissionError:
        print("Ошибка! Нет доступа к файлу")
    except (OSError, csv.Error):
        print("Ошибка при сохранении данных")

def load_books(): #из csv
    try:
        with open("books.csv", "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            books.clear()

            for row in reader:
                row["year"] = int(row["year"])
                row["pages"] = int(row["pages"])

                books.append(row)
        print("Данные загружены")

    except FileNotFoundError:
        print("Файл books.csv не найден")
    except PermissionError:
        print("Ошибка. Нет доступа к файлу")
    except ValueError:
        print("Ошибка. В файле содержатся некорректные числа")
    except KeyError:
        print("Ошибка. В файле отсутствуют необходимые столбцы")
    except UnicodeDecodeError:
        print("Ошибка. Не удалось прочитать кодировку файла")
    except (OSError, csv.Error):
        print("Ошибка при чтении файла")

def show_books():
    print("Список всех книг")

    if len(books) == 0:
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

        try:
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

        except EOFError:
            print("Ввод прерван")
            break
        except KeyboardInterrupt:
            print("Программа остановлена пользователем")
            break
main()
