import kammare
import klasser

title = R"""
 _______ _       _______________________________________________                         
(  ____ ( \     (  ___  \__   __\__   __(  ____ \__   __(  ____ \                        
| (    \| (     | (   ) |  ) (     ) (  | (    \/  ) (  | (    \/                        
| (_____| |     | |   | |  | |     | |  | (__      | |  | (_____                         
(_____  | |     | |   | |  | |     | |  |  __)     | |  (_____  )                        
      ) | |     | |   | |  | |     | |  | (        | |        ) |                        
/\____) | (____/| (___) |  | |     | |  | (____/\  | |  /\____) |                        
\_______(_______(_______)__)_(_  __)_(__(_______/_ )_(  \_______)_       _______ _______ 
(  ____ (__) (__(  ____ (  ___ \(  ___  ( (    /( (    /(  ____ ( \     (  ____ (  ____ \
| (    \/_______| (    )| (   ) | (   ) |  \  ( |  \  ( | (    \| (     | (    \| (    \/
| (__   (  ___  | (____)| (__/ /| (___) |   \ | |   \ | | (__   | |     | (_____| (__    
|  __)  | (   ) |     __|  __ ( |  ___  | (\ \) | (\ \) |  __)  | |     (_____  |  __)   
| (     | |   | | (\ (  | (  \ \| (   ) | | \   | | \   | (     | |           ) | (      
| )     | (___) | ) \ \_| )___) | )   ( | )  \  | )  \  | (____/| (____//\____) | (____/\
|/      (_______|/   \__|/ \___/|/     \|/    )_|/    )_(_______(_______\_______(_______/
                                                                                                                                                                             
"""
def print_title():
    print(title)

import time
def print_slow(message):
    for char in message:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()



def print_början():
    print_slow("Detta är ett textbaserat äventyrsspel där du navigerar genom kammare i slott, samlar på dig föremål och slåss mot monster")
    namn = input("Vad vill du heta under spelens gång?: ")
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

