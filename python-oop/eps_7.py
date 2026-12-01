class Hero:

    #class variabel
    jumlah = 0 
    def __init__(self,name,health):
        self.name = name
        self.health = health

        # variabel instance private
        self.__private = "private "

        # variabel instance protected
        self._protected = "protected"


Urara = Hero("Urara",100)

print(Urara.__dict__)
print(Urara._protected)        # bisa, ini "protected" - "hasilnya"