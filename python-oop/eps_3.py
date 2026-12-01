class Hero:
    #class variabel
    jumlah = 0
    def __init__(self, inputName, inputHealth, inputPower, inputArmor):
        # instance variabel
        self.name = inputName
        self.health = inputHealth
        self.power = inputPower
        self.armor = inputArmor
        Hero.jumlah += 1
        print("membuat hero dengan nama " + inputName)
        
hero1 = Hero("alu",100, 10, 4)
print(Hero.jumlah)
hero2 = Hero("miya",100, 15, 1)
print(Hero.jumlah)
hero3 = Hero(";layla",100, 100, 0)
print(Hero.jumlah)

