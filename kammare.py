import klasser
import random as rand
import printasaker

def fälla(spelaren):
    # if kammartyp == "fälla":
    skada = rand.choices([10, 25, 15], weights=[50, 10, 20], k=1)
    spelaren.hp -= skada[0]
    print(f"Du stötte på en fälla och har kvar {spelaren.hp} hp")




#if klasser.kammartyp == "kista":
def kista(spelaren):
    vapentyp = rand.choice(["svärd", "dolk", "spjut", "stridsklubba"])
    bonus = rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0]
    item_i_kistan = klasser.item(vapentyp, bonus)
    printasaker.print_slow(f"Du hittade en {item_i_kistan.name} med +{bonus} i bonus!")
    lägga_till_i_kista(spelaren,item_i_kistan)


def lägga_till_i_kista(spelare, nytt_item):
    if len(spelare.inventory)<5:
        spelare.inventory.append(nytt_item)
    else: 
        print("Inventoryt är fullt")
        svar = input("Vill du byta ut ett item i inventoryt, skriv ja om du vill")
        if svar.lower() == "ja":
            for i in range(len(spelare.inventory)):
                print(f"{i + 1}. {spelare.inventory[i].name}")
            while True:
                try:
                    val = int(input("Vilket nummer vill du byta ut? "))
                    if 1 <= val <= len(spelare.inventory):
                        break
                    else:
                        print(f"skriv mellan 1 och {len(spelare.inventory)}")
                except:
                    print("Skriv ett nummer, inte med bokstäver")
            spelare.inventory[val - 1] = nytt_item


def monster_fight(spelaren):
#while hp > 0:
    monster = rand.randint(5,30)
    spelarens_strengh = räkna_strengh(spelaren)
    print(spelarens_strengh)
    if spelarens_strengh < monster:
        print('Monstret slog ner dig!')
        spelaren.hp = spelaren.hp - 10
        print(f"Du förlorade 10hp och har {spelaren.hp} kvar")
    elif spelarens_strengh == monster:
        print('Oavgjort')
    else:
        print('Du slog ner monstret!')
        spelaren.level += 1
        print(f"Nu är du på level {spelaren.level}")

def räkna_strengh(spelare):
    total_strengh= spelare.strengh
    for item in spelare.inventory:
        total_strengh += item.strengh_bonus
    return total_strengh

