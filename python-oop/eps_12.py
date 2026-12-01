class Hero:
    def __init__(self,name,health):
        self.name = name
        self.health = health
class Hero_intellegent(Hero):
    pass
class Hero_strength(Hero):
    pass

lina = Hero('Lina',100)
bombom = Hero_intellegent('bombom',50)
axe = Hero_strength('Axe',110)

print(lina.name)
print(bombom.name)
print(axe.name)