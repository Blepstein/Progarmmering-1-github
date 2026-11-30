import klasser
import random as rand
def fälla(spelaren):
    # if kammartyp == "fälla":
    skada = rand.choices([10, 25, 15], weights=[50, 10, 20], k=1)
    spelaren.hp -= skada[0]
    print(f"Du stötte på en fälla och har kvar {spelaren.hp} hp")



svärd = klasser.inventory ("svärd",0,10)
dolk = klasser.inventory ("dolk",0,10)


#if klasser.kammartyp == "kista":
def kista(spelaren):
    #FÖR KISTOR OCH FÄLLOR
    frukter = [svärd, dolk]
    # Äpple har vikt 70, Banan 25, Drakfrukt 5 (totalt 100)
    resultat = rand.choices(frukter, weights=[70, 25], k=1)
    item_i_kistan = resultat[0]
    spelaren.inventory.append(item_i_kistan)
    print(f"Du hittade en {item_i_kistan.name}!")
    #om kistans items är mer än fem ska man behöva byta ut den

# #FÖR KISTOR OCH FÄLLOR
# frukter = ["Äpple", "Banan", "Drakfrukt"]
# # Äpple har vikt 70, Banan 25, Drakfrukt 5 (totalt 100)
# resultat = random.choices(frukter, weights=[70, 25, 5], k=1)


def monster_fight(spelaren):
#while hp > 0:
    monster = rand.randint(5,30)
    if spelaren.strengh < monster:
        print('Monstret slog ner dig!')
        spelaren.hp = spelaren.hp - 10
    elif spelaren.strengh == monster:
        print('Oavgjort')
    else:
        print('Du slog ner monstret!')
        spelaren.level += 1