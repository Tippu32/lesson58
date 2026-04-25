from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
            print("I can walk and run")
class snake(animal):
     def move(self):
            print("I can crawl")
class dog(animal):
        def move(self):
                print("I can walk and run")
class lion(animal):
        def move(self):
                print("I can walk and run")
# Create instances of each animal
human1 = human()
snake1 = snake()
dog1 = dog()
lion1 = lion()
# Call the move method for each animal
print("Human:")
human1.move()
print("\nSnake:")
snake1.move()
print("\nDog:")
dog1.move()
print("\nLion:")
lion1.move()