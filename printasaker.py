import kammare
import klasser

def print_början():
    print("Detta är ett textbaserat äventyrsspel där du navigerar genom kammare i slott, samlar på dig föremål och slåss mot monster")
    namn = input("Vad vill du heta under spelens gång: ?")
    return namn

def printa_inventory(self):
    if len(self.inventory) == 0:
            print("Ryggsäcken är tom.")
    for item in self.inventory:
        print(item.name, end=", ")
    print()

def print_egenskaper(self): 
    print(f"Du har {self.strengh} strengh och {self.hp} hp och är på {self.level} level", end="")
    print(" och i ditt inventory har du: ",end="")
    printa_inventory(self)