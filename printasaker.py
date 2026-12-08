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

# import time
# def print_medium(message):
#     for char in message:
#         print(char, end='', flush=True)
#         time.sleep(0.01)
#     print()

import time

def print_medium(message, end="\n"):
    for char in message:
        print(char, end='', flush=True)
        time.sleep(0.01)
    print(end, end="")

def print_slow(message):
    for char in message:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()

def print_början():
    print_medium("Detta är ett textbaserat äventyrsspel där du navigerar genom kammare i slott, samlar på dig föremål och slåss mot monster")
    print_slow("Vad vill du heta under spelens gång?")
    namn = input(">")
    return namn

def printa_inventory(spelare):
    if len(spelare.inventory) == 0:
        print_medium("Ryggsäcken är tom.")
        return
    for item in spelare.inventory:
        print_medium(f"{item.name} (+{item.strengh_bonus})", end=", ")
    print()


def print_egenskaper(spelare):
    print_medium(f"Du har {spelare.strengh} strength")
    print_medium(f"Du har {spelare.hp} HP")
    print_medium(f"Du är på level {spelare.level}")

    print_medium("Ditt inventory:")
    printa_inventory(spelare)
