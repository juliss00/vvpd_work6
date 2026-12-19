# Функция сохранения данных в CSV-файл
def save_books():
    # Открываем файл для записи
    with open("books.csv", "w", newline="", encoding="utf-8") as file:

        # Создаём объект для записи CSV
        writer = csv.DictWriter(
            file,
            fieldnames=["author", "title", "year", "pages"]
        )

        # Записываем названия столбцов
        writer.writeheader()

        # Записываем все книги
        writer.writerows(books)

    print("Данные успешно сохранены в файл books.csv!")


# Функция загрузки данных из CSV-файла
def load_books():
    try:
        # Открываем файл для чтения
        with open("books.csv", "r", newline="", encoding="utf-8") as file:

            # Создаём объект для чтения CSV
            reader = csv.DictReader(file)

            # Очищаем текущий список книг
            books.clear()

            # Перебираем все строки файла
            for row in reader:

                # Преобразуем год и количество страниц в числа
                row["year"] = int(row["year"])
                row["pages"] = int(row["pages"])

                # Добавляем книгу в список
                books.append(row)

        print("Данные успешно загружены!")

    except FileNotFoundError:
        print("Файл books.csv не найден!")


# Функция вывода всех книг
def show_books():
    print("\nСписок всех книг")

    # Проверяем, есть ли книги
    if len(books) == 0:
        print("Список книг пуст!")
        return

    # Выводим информацию о каждой книге
    for book in books:
        print("-------------------------")
        print("Автор:", book["author"])
        print("Название:", book["title"])
        print("Год издания:", book["year"])
        print("Количество страниц:", book["pages"])


# Основная часть программы
def main():

    # Запускаем бесконечный цикл меню
    while True:

        print("\n========== МЕНЮ ==========")
        print("1. Добавить книгу")
        print("2. Удалить книгу")
        print("3. Найти книгу")
        print("4. Сортировать книги")
        print("5. Фильтровать книги")
        print("6. Показать все книги")
        print("7. Сохранить данные в CSV")
        print("8. Загрузить данные из CSV")
        print("0. Выход")

        # Получаем выбор пользователя
        choice = input("Выберите действие: ")

        # Проверяем выбранный пункт меню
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
            print("Программа завершена!")
            break

        else:
            print("Неверный пункт меню!")


# Запускаем программу
if __name__ == "__main__":
    main()