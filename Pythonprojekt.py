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
        val= input(f"Hej {spelarens_namn} tryck s för att starta eller i för att se inventory eller e för egenskaper: ")
        if val=="s":
            break
        elif val=="i":
            printasaker.printa_inventory(spelare)
        elif val=="e":
            printasaker.print_egenskaper(spelare)
        else:
            print("Skriv s i eller e")

    while True:
        try:
            kammarnummer = int(input(printasaker.print_slow("Välj mellan kammare 1 2 eller 3 ")))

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


