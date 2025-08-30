import random
prvibroj=int(input("Unesite prvi broj"))
drugibroj=int(input("Unesite drugi broj"))
print(f"Imate 7 pokušaja za pogodit broj između {prvibroj} i {drugibroj}")

num=random.randint(prvibroj, drugibroj)
brojac=0
brojpokusaja=7

while brojpokusaja>brojac:
    brojac+=1
    rezultat=int(input("Unesite prvi pokusaj"))

    if rezultat==num:
        print(f"Bravo pogodili ste u {brojac} pokusaja")
        break
    elif brojac>=brojpokusaja:
        print("Ostali ste bez pokusaja")

    elif rezultat>num:
        print("Broj je prevelik")

    elif rezultat<num:
        print("Broj je premalen")

    