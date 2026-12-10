class Hero:
    pass


hero1 = Hero()  # object / instance
hero2 = Hero()
hero3 = Hero()

hero1.name = "Alucard"
hero1.health = 100

hero2.name = "Miya"
hero2.health = 100

hero3.name = "Layla"
hero3.health = 100

print(hero1)
print(hero1.__dict__)
print(hero1.name)
