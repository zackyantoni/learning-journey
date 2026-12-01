class Hero:

    def __init__(self,name,health,armor):
        self.name = name
        self.__health = health
        self.__armor = armor
        # self.info = "name {}: \n\t health: {}".format(self.__name,self.__health)

    @property
    def info(self):
        return "name {}: \n\t health: {}".format(self.name,self.__health)
    

sniper = Hero('sniper',100,10)

print(sniper.info)
print(sniper.__dict__)
sniper.name = 'ndadang'
print(sniper.info)



        