import random
import json

# === FILHANTERING ===
def ladda_highscore(filnamn="highscore.json"):
    try:
        with open(filnamn, "r") as f:
            data = json.load(f)
            return data
    except FileNotFoundError: #AI assisterad
        return []

def spara_highscore(highscore_lista, filnamn="highscore.json"):
    with open (filnamn, "w") as f :
        json.dump(highscore_lista, f, indent =4)

def rensa_highscore():
    tom_lista = []
    with open (filnamn, "w") as f :
        json.dump(tom_lista, f, indent =4)
    print("highscore är rensad!")

# === SPELOMGÅNG ===
def spela_omgang():
    antal = 0
    random_tal = random.randint(1, 100)
    while True:
        while True:
            try:
                gissning = int(input("Skriv gissning här: ")) #int recommendation stället för str av AI
                break
            except ValueError:
                print("Skriv ett tal!")
        print(random_tal)
        antal += 1
        if gissning == random_tal:
            print(f"Rätt! {antal} gissningar.")
            return antal
        elif gissning < random_tal:
            print("För lågt!")
        else:
            print("För högt!")

# === HIGHSCORE-VISNING ===
def visa_highscore(highscore_lista):
    if highscore_lista == []:
        print("Ingen highscore hittades!")
    sorterad = sorted (highscore_lista, key = lambda x : x ["gissningar"]) #AI assisterad

    for i, spelare in enumerate(sorterad, 1): #AI assisterad
        print(f"{i}. {spelare['namn']} - {spelare['gissningar']} gissningar")

# === HUVUDPROGRAM ===
def huvudprogram():
    highscore_lista = ladda_highscore()
    while True:
        print("--- HÖGT / LÅGT ---\n1. Spela ny omgång\n2. Visa highscore\n3. Rensa highscore\n4. Avsluta")
        val = input("Välj: ")
        if val == "1":
            antal = spela_omgang()
            namn = input("Skriv in ditt namn: ")
            spelare = {"namn": namn, "gissningar": antal} #AI assisterad
            highscore_lista.append(spelare)
            spara_highscore(highscore_lista)
        elif val == "2":
            visa_highscore(highscore_lista)
        elif val == "3":
            rensa_highscore()
        elif val == "4":
            break
        else:
            print("Skriv gilltig återgärd")


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()
