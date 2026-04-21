import random
import json

# === FILHANTERING ===

def ladda_highscore(filnamn="highscore.json"):
    with open (" data . json " , " r ") as f :
        data = json . load ( f )
    """
    Laddar highscore-listan från en JSON-fil.

    Parametrar:
        filnamn (str): Namnet på filen att läsa från

    Returnerar:
        list: En lista med dictionaries, varje dictionary har nycklarna "namn" och "gissningar"
              Returnerar tom lista om filen inte finns.
    """
    # TODO: Implementera funktionen
    # Tips: Använd try/except för FileNotFoundError
    # Tips: json.load() för att läsa
    pass


def spara_highscore(highscore_lista, filnamn="highscore.json"):
    with open (" data . json " , " w ") as f :
        json . dump ( data , f , indent =4)

    """
    Sparar highscore-listan till en JSON-fil.

    Parametrar:
        highscore_lista (list): Listan som ska sparas
        filnamn (str): Namnet på filen att skriva till
    """
    # TODO: Implementera funktionen
    # Tips: Använd json.dump() med indent=4 och ensure_ascii=False
    pass


def spela_omgang():
    antal = 0
    random_tal = str(random.randint(1, 100))
    while True:
        gissning = input("Skriv gissning här: ")
        antal += 1
        if gissning == str(random_tal):
            print(f"Rätt ! { antal } gissningar .")
            break
        elif gissning < random_tal:
            print("För lågt!")
        else:
            print("För högt!")
        #spelare = {}
        #spelare [" namn "] = namn # Variabel från användarens inmatning
        #spelare [" gissningar "] = antal # Variabel från användarens resultat

# === HIGHSCORE-VISNING ===

def visa_highscore(highscore_lista):
    print("wi")
    #sorterad = sorted (highscore , key = lambda x : x [" gissningar "])
    """
    Visar highscore-listan sorterad med bästa spelaren först.

    Parametrar:
        highscore_lista (list): Listan som ska visas
    """
    # TODO: Implementera funktionen
    # Tips: Kontrollera om listan är tom först
    # Tips: Sortera med sorted() och key=lambda x: x["gissningar"]
    # Tips: Använd enumerate() för att numrera spelarna från 1
    pass


# === HUVUDPROGRAM ===

def huvudprogram():
    """
    Huvudprogrammet som styr menyn och programflödet.
    """

    while True:
        print("--- HÖGT / LÅGT ---\n1. Spela ny omgång\n2. Visa highscore\n3. Avsluta")
        val = input("Välj : ")
        if val == "1":
            spela_omgang()
        elif val == "2":
            visa_highscore(val)
        elif val == "3":
            break
        else:
            print("Skriv gilltig återgärd")



    # TODO: Implementera huvudprogrammet
    # 1. Ladda highscore med ladda_highscore()
    # 2. Skapa en while-loop som visar menyn
    # 3. Menyn ska ha alternativen:
    #    1. Spela ny omgång
    #    2. Visa highscore
    #    3. Avsluta
    # 4. Vid val 1:
    #    - Anropa spela_omgang() för att få antalet gissningar
    #    - Fråga efter spelarens namn
    #    - Skapa en dictionary {"namn": namn, "gissningar": antal}
    #    - Lägg till i highscore-listan
    #    - Spara med spara_highscore()
    # 5. Vid val 2: anropa visa_highscore()
    # 6. Vid val 3: avsluta loopen
    pass


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()
