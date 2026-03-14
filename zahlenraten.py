import random

def leicht():
    secretnumber = random.randint(1,10)
    atempts = 0
    maxversuche = 5
    restversuche = maxversuche - atempts

    print("du hast 5 versuche frei")
    print("du musst gleich eine zahl zwischen 1 und 10 wählen")
    print("rate einfach eine zahl und drücke enter um zu testen ob es richtig war")
    print("viel glück")

    while atempts > 5:
        guess = int(input("Rate eine Zahl zwschen 1 und 10 "))
        atempts += 1
        if guess == secretnumber:
            print("Gratulation du hast richtig geraten 🎉🎉🎉")
            print(f"du hast ${atempts} versuche verbraucht")

        elif secretnumber < guess:
            print("deine zhal ist leider zu hoch")
            print(f"du hast ${atempts} versuche verbraucht")
            print(f"fu hats noch ${restversuche} versuche übrig")

        elif secretnumber > guess:
            print("deine zahl ist leider zu niedrig ")
            print(f"du hast ${atempts} versuche verbraucht")
            print(f"fu hats noch ${restversuche} versuche übrig")

        elif guess > 10 or guess < 1:
            print("bitte gib eine gültige zahl ein")

        elif atempts == 5:
            print("du hast zu viele falsche versuche sorry du hast verloren")
            print(f"die gesuchte zahl war " +secretnumber)
            weitermachen = input("willt du wietermachen ? Ja/Nein ").lower()

            if weitermachen == "ja":
                    return
    leicht()

def schwer():
    secretnumber = random.randint(1, 25)
    atempts = 0 


    print("du hast 3 versuche frei")
    print("du musst gleich eine zahl zwischen 1 und 25 wählen")
    print("rate einfach eine zahl und drücke enter um zu testen ob es richtig war")
    print("viel glück")

    while atempts > 3:
        guess = int(input("gib bitte deine zahl ein "))
        atempts += 1 

        if guess == secretnumber:
            print("Gratulation du hast richtig geraten 🎉🎉🎉")
            print(f"du hast ${atempts} versuche verbraucht")

        elif guess > 25 or guess < 1:
            print("bitte gib eine gültige zahl ein")

        elif atempts == 3:
            print("du hast zu viele falsche versuche sorry du hast verloren")
            print(f"die gesuchte zahl war " +secretnumber)
            weitermachen = input("willt du wietermachen ? Ja/Nein ").lower()

            if weitermachen == "ja":
                    return
    schwer()

            


def moti():
    motivationsfrage = input("willt du es nochmal versuchen? Ja/Nein ").lower()

    if motivationsfrage == "nein":
        print("Tschüss!!")
        return 0



#begin des programms
print("Wilkommen beim Zahlen raten!")
print("Möchtest du en leichten oder schweren Modus?")


x = True
while x:

    schwierigkeitsgrad = input("Für den leichten Modus schriebe bitte leicht und für den schweren schreibe bitte schwer ").lower()

    if schwierigkeitsgrad == "leicht":
        x = False
        leicht()
    elif schwierigkeitsgrad == "schwer":
        x = False
        schwer()
    else:
        print("falsche eingabe")
        moti()