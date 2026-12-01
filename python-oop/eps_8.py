class Hero:
    def __init__(self,name,health,attackPower):
        self.__name = name  
        self.__health = health
        self.__attackPower = attackPower

    # getter
    def getName(self):
        return self.__name
    def getHealth(self):
        return self.__health
    # setter 
    def diserang(self,serangPower):
        self.__health -= serangPower
    def setAttackPower(self,nilaibaru):
        self.__attackPower = nilaibaru
    
# awal dari game
Grock = Hero("Grock",50,5)

# game berjalan
print(Grock.getName())
print(Grock.getHealth())
Grock.diserang(5)
print(Grock.getHealth())