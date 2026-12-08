import klasser
import random as rand
import printasaker

def fälla(spelaren):
    skada = rand.choices([5, 15, 10], weights=[50, 20, 30], k=1)
    spelaren.hp -= skada[0]
    printasaker.print_slow(f"Du stötte på en fälla och förlorade {skada[0]}hp nu har du {spelaren.hp} hp kvar")


def kista(spelaren):
    vapentyp = rand.choice(["Svärd", "Dolk", "Spjut", "Stridsklubba"])
    bonus = rand.choices([5, 8, 2], weights=[50, 30, 20], k=1)[0]
    item_i_kistan = klasser.item(vapentyp, bonus)
    printasaker.print_slow(f"Du hittade en {item_i_kistan.name} med +{bonus} i bonus!")
    lägga_till_i_kista(spelaren,item_i_kistan)


def lägga_till_i_kista(spelare, nytt_item):
    if len(spelare.inventory)<5:
        spelare.inventory.append(nytt_item)
    else: 
        print("Inventoryt är fullt")
        while True:
            printasaker.print_medium("Vill du byta ut ett item i inventoryt, skriv 'ja' om du vill eller 'nej'")
            svar = input(">")
            if svar.lower() == "ja":
                for i in range(len(spelare.inventory)):
                    print(f"{i + 1}. {spelare.inventory[i].name} (+{spelare.inventory[i].strengh_bonus})")
                while True:
                    try:
                        printasaker.print_medium("Vilket nummer vill du byta ut? ")
                        val = int(input(">"))
                        if 1 <= val <= len(spelare.inventory):
                            break
                        else:
                            print(f"skriv mellan 1 och {len(spelare.inventory)}")
                    except:
                        print("Skriv ett nummer, inte med bokstäver")
                spelare.inventory[val - 1] = nytt_item
                break
            elif svar.lower() == "nej":
                printasaker.print_medium("Du behöll ditt inventory")
                break
            else:
                printasaker.print_medium("Skriv 'Ja' eller 'Nej'")

def monster_fight(spelaren):
    monster = rand.choices(
    [rand.randint(5, 15), rand.randint(12, 22), rand.randint(18, 25)],
    weights=[50, 35, 15],
    k=1
    )[0]
    spelarens_strengh = räkna_strengh(spelaren)
    if spelarens_strengh < monster:
        skillnad = monster - spelarens_strengh
        skada = skillnad 
        printasaker.print_slow('Monstret slog ner dig!')
        spelaren.hp -= skada
        printasaker.print_medium(f"Du förlorade {skada} HP och har {spelaren.hp} kvar")
    elif spelarens_strengh == monster:
        print('Oavgjort')
    else:
        printasaker.print_slow('Du slog ner monstret!')
        spelaren.level += 1
        printasaker.print_medium(f"Nu är du på level {spelaren.level}")

def räkna_strengh(spelare):
    total_strengh= spelare.strengh
    for item in spelare.inventory:
        total_strengh += item.strengh_bonus
    return total_strengh

