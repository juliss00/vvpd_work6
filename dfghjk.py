from datetime import datetime, date, timedelta #текст в дату/время,работа с календарными датами,вычисление промежутков времени
from decimal import Decimal #онли десятичные

DATE_FORMAT = "%Y-%m-%d" #формат даты

goods = {} #словарь для хранения продуктов(название продукта и список его партий)(ключ-значение)

def add(items, title, amount, expiration_date=None): #добавляем продукты(словарь,название,кол-во,срок годности)
    if title not in items:
        items[title] = [] #наличие в словаре
    if expiration_date is not None:
        expiration_date = datetime.strptime( #текст в дату
            expiration_date, DATE_FORMAT
        ).date()
    items[title].append({ #новый элемент в конец списка
        "amount": Decimal(str(amount)),
        "expiration_date": expiration_date
    })

def add_by_note(items, note): #строкой все данные продукта
    parts = note.split()
    expiration_date = None
    try:
        datetime.strptime(parts[-1], DATE_FORMAT) #дату в конец списка
        expiration_date = parts[-1] #в отдельную переменную
        parts = parts[:-1] #удал последний эл
    except ValueError:
        pass

    amount = Decimal(parts[-1]) #кол-во ластовое
    title = " ".join(parts[:-1]) #из-за note объеденяем все, кроме последнего в название(тк ластовое - кол-во)

    add(items, title, amount, expiration_date)

def find(items, needle):#без учета регистра ищем
    result = []
    for title in items: #ищем продукт в словаре
        if needle.lower() in title.lower(): #перевод в нижний регистр
            result.append(title)
    return result

def get_amount(items, needle): #общее кол-во каждого продукта (который отобрали выше)
    result = {}
    titels = find(items, needle)
    amounts = Decimal("0") #обнуляем счетчик (переменная для подсчета с 0)
    for title in titels:
        for batch in items[title]: #партии продукта
            amounts += batch["amount"] #кол-во оконч привезенного продукта
        result[title] = amounts #домой в словарь
    return amounts

def get_expired(items, in_advance_days=0):
    today = date.today()
    expiration_limit = today + timedelta(days=in_advance_days)
    expired = []
    for title in items:
        amounts = Decimal("0")
        found = False
        for batch in items[title]:
            expiration_date = batch["expiration_date"]
            if expiration_date is not None and expiration_date <= expiration_limit:
                amounts += batch["amount"]
                found = True
        if found:
            expired.append((title, amounts))
    return expired

add(goods, "Фасоль", 10,"2026-10-27")
add(goods, "Бульдак", 3, "2026-10-10")
add(goods, "Бульдак", 2,)

add_by_note(goods, "Фасоль стручковая 5 2026-10-27")
add_by_note(goods, "Бананы 1 2026-10-15")
add_by_note(goods, "Бананы африканские 2 2026-10-18")

print("Все продукты:")
print(goods)

print("Поиск продуктов по слову 'Бананы':")
print(find(goods,"Бананы"))

print("Количество продуктов по слову 'Бульдак':")
print(get_amount(goods, "Бульдак"))

print("Продукты, срок годности которых наступит в ближайшие 5 дней:")
print(get_expired(goods, 5))
