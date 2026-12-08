import re

t1 = open("task1-ru.txt", encoding="utf-8").read()
print("Слова на е:", re.findall(r"\b[А-Яа-яЁё]+[еЕ]\b", t1))
print("Числа в скобках:", re.findall(r"\(\s*\d+(?:[.,]\d+)?\s*\)", t1))

t2 = open("task2.html", encoding="utf-8").read()
print("Размеры изображений:", re.findall(r'<img\b(?=[^>]*\bwidth="(\d+)")(?=[^>]*\bheight="(\d+)")[^>]*>', t2))

t3 = open("task3.txt", encoding="utf-8").read().split()

ids = [x for x in t3 if re.fullmatch(r"\d{1,3}", x)]
names = [x for x in t3 if re.fullmatch(r"[A-Z][a-z]+", x)]
mails = [x for x in t3 if re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", x)]
dates = [x for x in t3 if re.fullmatch(r"\d{4}-\d{2}-\d{2}", x)]
sites = [x for x in t3 if re.fullmatch(r"https?://\S+", x)]

rows = sorted(zip(map(int, ids), names, mails, dates, sites))
with open("task3.csv", "w", encoding="utf-8-sig") as f:
    f.write("ID;Фамилия;Электронная почта;Дата регистрации;Сайт\n")
    for row in rows:
        f.write(";".join(map(str, row)) + "\n")

add = open("task_add.txt", encoding="utf-8").read()
print("Даты:", re.findall(r"(?<![0-9A-Za-z])(?:\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4})(?![0-9A-Za-z])", add))
print("Файлы:", re.findall(r"(?<![0-9A-Za-z])[A-Za-z0-9_\-()#]*[A-Za-z][A-Za-z0-9_\-()#]*\.[A-Za-z0-9]{1,5}(?![0-9A-Za-z])", add))
print("Телефоны:", re.findall(r"(?<![0-9A-Za-z])\+\d[\d\-()]{7,}\d(?![0-9A-Za-z])", add))