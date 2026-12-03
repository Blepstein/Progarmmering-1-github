import klasser
import random as rand
def fälla(spelaren):
    # if kammartyp == "fälla":
    skada = rand.choices([10, 25, 15], weights=[50, 10, 20], k=1)
    spelaren.hp -= skada[0]
    print(f"Du stötte på en fälla och har kvar {spelaren.hp} hp")



svärd = klasser.item ("svärd", rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0])
dolk = klasser.item ("dolk", rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0])
spjut = klasser.item ("spjut", rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0])
stridsklubba = klasser.item ("stridsklubba", rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0])


#if klasser.kammartyp == "kista":
def kista(spelaren):
    vapentyp = rand.choice(["svärd", "dolk", "spjut", "stridsklubba"])
    bonus = rand.choices([10, 15, 20], weights=[50, 30, 20], k=1)[0]
    
    item_i_kistan = klasser.item(vapentyp, bonus)
    spelaren.inventory.append(item_i_kistan)
    print(f"Du hittade en {item_i_kistan.name} med +{bonus} i bonus!")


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


