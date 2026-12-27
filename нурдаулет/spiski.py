#13
# numbers = [1, 2, 3, 4, 5]
# print("Первый элемент:", numbers[0])
# print("Последний элемент:", numbers[-1])
# print("Длина списка:", len(numbers))
# print("Сумма всех чисел:", sum(numbers))
# print("Самое большое число:", max(numbers))

# #14
# city = ["Астана", "Алматы", "Шымкент"]
# city.append("Караганда")
# city.insert(1, "Караганда")
# city.remove("Шымкент")
# print(city)

#15
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print("Первые три числа:", numbers[:3])
# print("Последние три числа:", numbers[-3:])
# numbers.reverse()           
# print("reverse():", numbers)

#16
# corteg = ("Играть в футбол", "Читать книги", "Смотреть фильмы", "Писать код")
# print("второй элемент:", corteg[1])
# print("длина кортежа:", len(corteg))
# print("Читать книги" in corteg)

#17
# me = {"name": "Нурдаулет",
#        "age": 15,
#          "city": "Темиртау",
#             "hobby": "Программирование"}
# print("Имя:", me["name"])
# print("Возраст:", me.get("age"))
# print("Город:", me.get("city"))
# print("Хобби:", me.get("hobby"))
# me["age"] = 16
# print("Измененный возраст:", me["age"])

#7
# numbers = [1, 2, 3, 4, 5]
# positive_numbers = [num for num in numbers if num > 0]
# negative_numbers = [num for num in numbers if num < 0]
# zero_numbers = [num for num in numbers if num == 0]
# print("Положительные числа:", positive_numbers)
# print("Отрицательные числа:", negative_numbers)
# print("Нули:", zero_numbers)

#8
# numbers = [6, 9, 1, 4, 7]
# vliateltni = sorted(numbers)[-2] 
# print("Второй по величине элемент:", vliateltni)

#9
# tovary = ["Телефон", "Ноутбук", "Планшет", "Наушники", "Клавиатура"]
# tovary.remove("Планшет")
# Nalichie = "Телефон" in tovary

import random

class Coin:
    def __init__(self, price = 10, value = "золотая"):
        self.price = price
        self.value = value

    def __str__(self):
        return f'номинал: {self.value}, цена: {self.price}'

    def flip(self):
        sides = ["Орел", "Решка"]
        result = random.choice(sides)
        print(f"Уважаемый Вам Выпало : ", result)

coin1 = Coin(price = 20, value = 'серебрянная')
print(coin1)

coin1.flip()

#5
