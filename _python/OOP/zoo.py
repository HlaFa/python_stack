class Animal:
    def __init__(self,name,age=0,health=10,happiness=10):
        self.name=name
        self.age=age
        self.health=health
        self.happiness=happiness

    def display_info(self):
        print(f"{self.__class__.__name__} _ Name:{self.name} _Age:{self.age} _ Health:{self.health} _ Happiness:{self.happiness}") 
   
    def feed(self):
        self.health +=10
        self.happiness +=10
        
class Lion(Animal):
    def __init__(self, name, age=1, health=50, happiness=50,strength = 90):
        super().__init__(name, age, health, happiness)
        self.strength=strength
   
    def feed(self):
       self.health +=15
       self.happiness +=3
    def display_info(self):
        super().display_info() 
        print(f"Strength:{self.strength}")  
    

class Tiger(Animal):
    def __init__(self, name, age=3, health=60, happiness=70,speed = 70):
        super().__init__(name, age, health, happiness)
        self.speed=speed
        
    def feed(self):
       self.health +=20
       self.happiness +=15

    def display_info(self):
        super().display_info() 
        print(f"Speed:{self.speed}")     

class Monkey(Animal):
    def __init__(self, name,favorite_food="banana", age=5, health=80, happiness=100,):
        super().__init__(name, age, health, happiness)
        self.favorite_food=favorite_food

    def feed(self):
        self.health +=10
        self.happiness +=20

    def display_info(self):
        super().display_info() 
        print(f"Favorite Food:{self.favorite_food}")      

class Zoo:
    def __init__(self, zoo_name):
        self.animals = []
        self.name = zoo_name

    def add_animal(self, animal):
        self.animals.append(animal)

    def print_all_info(self):
        print("-"*30, self.name, "-"*30)

        for animal in self.animals:
            animal.display_info()

    def feed_all(self):
        for animal in self.animals:
            animal.feed()

zoo1 =Zoo("Safari")  
zoo1.add_animal(Lion("lei"))
zoo1.add_animal(Monkey("keni"))
zoo1.add_animal(Tiger("ti",5))

zoo1.print_all_info()
zoo1.feed_all()
zoo1.print_all_info()
