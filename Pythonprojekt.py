import klasser
import printasaker
import kammare
import random as rand

printasaker.print_title()
spelarens_namn = printasaker.print_början()
spelare = klasser.player (10, 100,[], 1)


dorrar = ["Monster", "Kista", "Fälla"]



while spelare.hp>0 and spelare.level<10:
    rand.shuffle(dorrar)
    while True:
        printasaker.print_medium(f"Hej {spelarens_namn} tryck 'S' för att välja mellan kammare eller 'I' för att se inventory eller 'E' för egenskaper: ")
        val= input("> ")
        if val.lower() =="s":
            break
        elif val.lower() =="i":
            printasaker.printa_inventory(spelare)
        elif val.lower() =="e":
            printasaker.print_egenskaper(spelare)
        else:
            print("Skriv 'S' 'i' eller 'E' ")

    while True:
        try:
            printasaker.print_medium("Välj mellan kammare 1 2 eller 3 ")
            kammarnummer = int(input("> "))

            if kammarnummer == 1 or kammarnummer == 2 or kammarnummer == 3:
                break
            else:
                print("Skriv 1 2 eller 3")
                continue
        except:
            print("Skriv 1 2 eller 3 med siffror")
    kammartyp = dorrar[kammarnummer - 1]
    print("Bakom dörren finns:", dorrar[kammarnummer - 1])
    if kammartyp=="Monster":
        kammare.monster_fight(spelare)
    elif kammartyp=="Fälla":
        kammare.fälla(spelare)
    elif kammartyp=="Kista":
        kammare.kista(spelare)

if spelare.level==10:
    printasaker.print_slow("Du nådde level 10 och klarade spelet")
elif spelare.hp<=0:
    printasaker.print_slow("Du förlora all din hp och dog")