# 1
#
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#
# class Bird(Animal):
#     def __init__(self, name, color, place, wing_size, food):
#         super().__init__(name)
#         self.color = color
#         self.place = place
#         self.wing_size = wing_size
#         self.food = food
#
#     def info(self):
#         print(f"{self.name} - {self.color}, {self.place}, "
#               f"qanoti: {self.wing_size}, ozuqasi: {self.food}")
#
#
# class Mammal(Animal):
#     def __init__(self, name, color, place, size, food):
#         super().__init__(name)
#         self.color = color
#         self.place = place
#         self.size = size
#         self.food = food
#
#     def info(self):
#         print(f"{self.name} - {self.color}, {self.place}, {self.size}, {self.food}")
#
#
# class Reptile(Animal):
#     def __init__(self, name, place, scale_size, size, food):
#         super().__init__(name)
#         self.place = place
#         self.scale_size = scale_size
#         self.size = size
#         self.food = food
#
#     def info(self):
#         print(f"{self.name} - {self.place}, {self.scale_size}, {self.size}, {self.food}")
#
#
# class Fish(Animal):
#     def __init__(self, name, place, color, food):
#         super().__init__(name)
#         self.place = place
#         self.color = color
#         self.food = food
#
#     def info(self):
#         print(f"{self.name} - {self.place}, {self.color}, ozuvqasi: {self.food} ")
#
#
# eagle = Bird("Burgut", "Jigarrang", "Tog'", "2 m", "Go'sht")
# eagle.info()
#
# monkey = Mammal("Monkey", "qora", "jungli", "about 50sm", "banan")
# monkey.info()
#
# ilon = Reptile("Snake", "quruq joylarda", "about 10 sm", "2 m", "Go'sht" )
# ilon.info()
#
# akula = Fish("Oq-akula", "suv ostida", "oq", "Go'sht")
# akula.info()


# standart 1


#standart 2

# Bo'sh Country sinfi
class Country:
    pass


# Rossiya sinfi
class Russia(Country):
    def __init__(self):
        self.population = 0
        self.area = 17098242  # km²

    def setPopulation(self, population):
        self.population = population

    def getPopulation(self):
        return self.population


# Kanada sinfi
class Canada(Country):
    def __init__(self):
        self.population = 0
        self.area = 9984670  # km²

    def setPopulation(self, population):
        self.population = population

    def getPopulation(self):
        return self.population


# Germaniya sinfi
class Germany(Country):
    def __init__(self):
        self.population = 0
        self.area = 357022  # km²

    def setPopulation(self, population):
        self.population = population

    def getPopulation(self):
        return self.population


# Obyektlar yaratish
russia = Russia()
canada = Canada()
germany = Germany()

# Aholi sonini o'rnatish
russia.setPopulation(146000000)
canada.setPopulation(41000000)
germany.setPopulation(84000000)

# Natijalarni chiqarish
print("Rossiya aholisi:", russia.getPopulation())
print("Kanada aholisi:", canada.getPopulation())
print("Germaniya aholisi:", germany.getPopulation())







