class Hero:
    # class variebel
    jumlah_hero = 0
    def __init__(self, inputName, inputHealth, inputPower, inputArmor):
        self.name = inputName
        self.health = inputHealth
        self.power = inputPower
        self.armor = inputArmor
        Hero.jumlah_hero += 1
    # void function, method tanpa return
    def siapa(self):
        print("Namaku adalah " + self.name)
    # method dengan argument, tanpa return
    def healthUp(self,UP):
        self.health += UP
    # method dengan return
    def getHealth(self):
        return self.health
        
hero1 = Hero('Alucard', 100, 10, 5)
hero2 = Hero('alice', 100, 60,3)
hero1.siapa()
hero2.healthUp(10)

print(hero1.__dict__)
print(hero2.__dict__)
print(hero1.getHealth())