import klasser
import random as rand
def fälla(spelaren):
    # if kammartyp == "fälla":
    skada = rand.choices([10, 25, 15], weights=[50, 10, 20], k=1)
    spelaren.hp -= skada[0]
    print(f"Du stötte på en fälla och har kvar {spelaren.hp} hp")



svärd = klasser.item ("svärd",10)
dolk = klasser.item ("dolk",10)
spjut = klasser.item ("spjut",10)
stridsklubba = klasser.item ("stridsklubba",10)


#if klasser.kammartyp == "kista":
def kista(spelaren):
    #FÖR KISTOR OCH FÄLLOR
    frukter = [svärd, dolk, spjut, stridsklubba]
    # Äpple har vikt 70, Banan 25, Drakfrukt 5 (totalt 100)
    resultat = rand.choices(frukter, weights=[70, 25, 10, 5], k=1)
    item_i_kistan = resultat[0]
    spelaren.inventory.append(item_i_kistan)
    print(f"Du hittade en {item_i_kistan.name}!")
    lägga_till_i_kista(spelaren,resultat)
    #om kistans items är mer än fem ska man behöva byta ut den


def lägga_till_i_kista(spelare, nytt_item):
    if len(spelare.inventory)<5:
        spelare.inventory.append(nytt_item)
    else: 
        print("Inventoryt är fullt")
        svar = input("Vill du byta ut ett item i inventoryt")
        if svar == "ja":
            printasaker.printa_inventory(spelare)
            for i in range(len(self.inventory)):
                print(f"{i + 1}. {self.inventory[i].name}")
                val = int(input("Vilket nummer vill du byta ut? "))
                inventory[val - 1] = ny_item







def monster_fight(spelaren):
#while hp > 0:
    monster = rand.randint(5,30)
    if spelaren.strengh < monster:
        print('Monstret slog ner dig!')
        spelaren.hp = spelaren.hp - 10
        print(f"Du förlorade 10hp och har {spelaren.hp} kvar")
    elif spelaren.strengh == monster:
        print('Oavgjort')
    else:
        print('Du slog ner monstret!')
        spelaren.level += 1
        print(f"Nu är du på level {spelaren.level}")


