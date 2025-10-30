import random

lista = []

def syota_arvot():
    print("\nSyötä arvot: \n ")
    while True:
        arvo = input("-> ")
        if arvo == "-":
            break
        else:
            lista.append(arvo)

def aloitus():
    print("")
    print("Anna arvot jokainen omalle rivilleen. Kun olet valmis, syötä -.")
   
    syota_arvot()
    randomize()
           
           
def randomize():
    print("\nSatunnaistetaan...")
    maara = len(lista)
    for i in range(maara):
        satunnainen = random.choice(lista)
        lista.remove(satunnainen)
        print(f"{i}. {satunnainen}")

def valikko():
    print("\n\n-------------- RANDOMIZER ------------------\n")
    print("Valitse toiminto:")
    print("1. Aloita satunnaistaminen.")
    print("2. Lopeta.")
    while True:
        valinta = input()
        if valinta == "1":
            main()
        if valinta == "2":
            quit()
        else:
            print("Valitsemaasi toimintoa ei ole olemassa.")
            
def main():
    aloitus()
    print("\n-----------------")
    input("Paina enteriä jatkaaksesi: ")
    valikko()
    
valikko()