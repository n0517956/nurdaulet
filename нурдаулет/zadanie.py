
import random

class Hero:
    def __init__(self, name, health, attack, defence):
        self.name = name
        self.health = health
        self.attack = attack
        self.defence = defence

    def is_alive(self):
        return self.health > 0

    def attacked(self, amount):
        actual = max(1, amount - self.defence)
        self.health = max(0, self.health - actual)
        return actual


class Warrior(Hero):
    def __init__(self, name):
        super().__init__(name, 120, 25, 8)
        self.armour = 10

    def __str__(self):
        return f"Воин: {self.health} HP, атака {self.attack}, защита {self.defence}"


class Mag(Hero):
    def __init__(self, name):
        super().__init__(name, 80, 35, 4)
        self.mana = 10

    def __str__(self):
        return f"Маг: {self.health} HP, атака {self.attack}, защита {self.defence}"


class Plut(Hero):
    def __init__(self, name):
        super().__init__(name, 100, 28, 6)
        self.aura = 77

    def __str__(self):
        return f"Плут: {self.health} HP, атака {self.attack}, защита {self.defence}"


class Enemy:
    def __init__(self, name, hp=30, damage=10):
        self.name = name
        self.hp = hp
        self.damage = damage

    def is_alive(self):
        return self.hp > 0

    def attacked(self, amount):
        self.hp = max(0, self.hp - amount)
        return amount


class Goblin(Enemy):
    def __init__(self):
        super().__init__("Гоблин", 30, 12)
        self.aggression = 72

class Pekka(Enemy):
    def __init__(self):
        super().__init__("Пекка", 100, 30)
        self.aggresion = 100

class Zombi(Enemy):
    def __init__(self):
        super().__init__("Зомби", 50, 5)
        self.aggresion = 30


class Room:
    def __init__(self, name, enemy_count):
        self.name = name
        self.enemy_count = enemy_count


rooms_pool = [
    Room("Комната 1", 8),
    Room("Комната 2", 6),
    Room("Комната 3", 2),
    Room("Комната 4", 9),
    Room("Комната 5", 1)
]


print("===== ПРИКЛЮЧЕНИЕ =====")

name = input("Введите имя героя: ")

print("\nВыбери героя:")
print("1. Воин")
print("2. Маг")
print("3. Плут")

choice = input("Твой выбор: ")

if choice == "1":
    hero = Warrior(name)
elif choice == "2":
    hero = Mag(name)
elif choice == "3":
    hero = Plut(name)
else:
    print("Неправильный выбор!")
    exit()

print("\nТы выбрал героя!")
print(hero)
print("\nВыбери сложность: ")
print("1.Легкий с гоблинами")
print("2.Средний с зомби")
print("3.Сложный с пекками")

choice = input("Твой выбор: ")

if choice == "1":
    random.shuffle(rooms_pool)

for room in rooms_pool:
    print(f"\n===== {room.name} =====")
    print(f"В комнате {room.enemy_count} гоблинов")

    for i in range(room.enemy_count):
        if not hero.is_alive():
            break

        goblin = Goblin()

        print(f"\nПоявился Гоблин №{i + 1}!")

        while hero.is_alive() and goblin.is_alive():

            print("\n1. Атаковать")
            print("2. Посмотреть HP")
            print("3. Выйти из игры")

            action = input("Действие: ")

            if action == "1":
                damage = random.randint(
                    hero.attack - 5,
                    hero.attack + 5
                )

                goblin.attacked(damage)

                print(f"\nТы нанес {damage} урона!")

                if not goblin.is_alive():
                    print("Ты победил гоблина!")
                    break

                received = hero.attacked(goblin.damage)

                print(f"Гоблин нанес тебе {received} урона!")

            elif action == "2":
                print(f"\nТвое HP: {hero.health}")
                print(f"HP гоблина: {goblin.hp}")

            elif action == "3":
                print("Ты покинул игру!")
                exit()

            else:
                print("Неправильный выбор!")

    if not hero.is_alive():
        print("\nТы проиграл!")
        break

if hero.is_alive():
    print("\nПоздравляю!")
    print(f"{name}, ты прошел все комнаты!")
    print(f"Осталось здоровья: {hero.health}")

elif choice == "2":
    random.shuffle(rooms_pool)

for room in rooms_pool:
    print(f"\n===== {room.name} =====")
    print(f"В комнате {room.enemy_count} зомби")

    for i in range(room.enemy_count):
        if not hero.is_alive():
            break

        zombi = Zombi()

        print(f"\nПоявился Зомби №{i + 1}!")

        while hero.is_alive() and zombi.is_alive():

            print("\n1. Атаковать")
            print("2. Посмотреть HP")
            print("3. Выйти из игры")

            action = input("Действие: ")

            if action == "1":
                damage = random.randint(
                    hero.attack - 5,
                    hero.attack + 5
                )

                zombi.attacked(damage)

                print(f"\nТы нанес {damage} урона!")

                if not zombi.is_alive():
                    print("Ты победил гоблина!")
                    break

                received = hero.attacked(zombi.damage)

                print(f"Зомби нанес тебе {received} урона!")

            elif action == "2":
                print(f"\nТвое HP: {hero.health}")
                print(f"HP зомби: {zombi.hp}")

            elif action == "3":
                print("Ты покинул игру!")
                exit()

            else:
                print("Неправильный выбор!")

    if not hero.is_alive():
        print("\nТы проиграл!")
        break

if hero.is_alive():
    print("\nПоздравляю!")
    print(f"{name}, ты прошел все комнаты!")
    print(f"Осталось здоровья: {hero.health}")
elif choice == "3":
    random.shuffle(rooms_pool)

for room in rooms_pool:
    print(f"\n===== {room.name} =====")
    print(f"В комнате {room.enemy_count} Пекка")

    for i in range(room.enemy_count):
        if not hero.is_alive():
            break

        pekka = Pekka()

        print(f"\nПоявился Пекка №{i + 1}!")

        while hero.is_alive() and pekka.is_alive():

            print("\n1. Атаковать")
            print("2. Посмотреть HP")
            print("3. Выйти из игры")

            action = input("Действие: ")

            if action == "1":
                damage = random.randint(
                    hero.attack - 5,
                    hero.attack + 5
                )

                pekka.attacked(damage)

                print(f"\nТы нанес {damage} урона!")

                if not pekka.is_alive():
                    print("Ты победил гоблина!")
                    break

                received = hero.attacked(pekka.damage)

                print(f"Пекка нанес тебе {received} урона!")

            elif action == "2":
                print(f"\nТвое HP: {hero.health}")
                print(f"HP пекки: {goblin.hp}")

            elif action == "3":
                print("Ты покинул игру!")
                exit()

            else:
                print("Неправильный выбор!")

    if not hero.is_alive():
        print("\nТы проиграл!")
        break

if hero.is_alive():
    print("\nПоздравляю!")
    print(f"{name}, ты прошел все комнаты!")
    print(f"Осталось здоровья: {hero.health}")
else:
    print("Неправильный выбор")
    exit()