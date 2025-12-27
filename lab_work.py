import random

# класи та нащадки
class Hero:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def get_info(self):
        return f"{self.__class__.__name__}: {self.name} (HP: {self.health})"

class Warrior(Hero):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

class Mage(Hero):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

class Archer(Hero):
    def __init__(self, name, health, accuracy):
        super().__init__(name, health)
        self.accuracy = accuracy

print("Налаштування RPG загону")
player_name = input("Введіть ім'я вашого командира: ")

grid_size = 3
battlefield = [] 
names_pool = ["Arthas", "Illidan", "Rexxar", "Luna", "Nerzul"]

for r in range(grid_size):
    row = []
    for c in range(grid_size):
        if r == 0 and c == 0:
            new_hero = Warrior(player_name, 200, 50)
        else:
            role = random.choice(["warrior", "mage", "archer"])
            name = random.choice(names_pool) + f"-{r}{c}"
            hp = random.randint(80, 120)
            
            if role == "warrior":
                new_hero = Warrior(name, hp, 20)
            elif role == "mage":
                new_hero = Mage(name, hp, 100)
            else:
                new_hero = Archer(name, hp, 90)
        row.append(new_hero)
    battlefield.append(row)

print("\n Карта загону на полі")
for row in battlefield:
    formatted_row = [f"[{h.get_info()}]" for h in row]
    print(" | ".join(formatted_row))

# розрахунки
print("\n Аналітичний звіт")

total_hp_diagonal = 0
mage_count = 0
warrior_names = []

for r in range(grid_size):
    for c in range(grid_size):
        hero = battlefield[r][c]
        
        if isinstance(hero, Mage):
            mage_count += 1
        if isinstance(hero, Warrior):
            warrior_names.append(hero.name)
        if r == c:
            total_hp_diagonal += hero.health

print(f"кількість магів: {mage_count}")
print(f"HP на головній діагоналі: {total_hp_diagonal}")
print(f"список воїнів: {', '.join(warrior_names)}")