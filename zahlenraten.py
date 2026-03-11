import random

def leicht():
    secretnumber = random.randint(1,10)
    atempts = 0

    print("du hast 5 versuche frei")
    print("rate einfach eine zahl und drücke enter um zu testen ob es richtig war")
    while atempts > 5:
        guess = int(input("Rate eine Zahl zwschen 1 und 10 "))
        atempts += 1
        if int(guess) == int(secretnumber):
            print("Gratulation d hats richtig geraten 🎉🎉🎉")
            
        elif secretnumber < guess:
            print("deine zhal ist leider zu hoch")

        elif secretnumber > guess:
            print("deine zahl ist leider zu niedrig ")

        elif guess > 10 or guess < 1:
            print("bitte gib eine gültige zahl ein")

        elif atempts == 5:
            print("du hast zu viele falsche versuche sorry du hast verloren")
            weitermachen = input("willt du wietermachen ? Ja/Nein ").lower()

            if weitermachen == "ja":
                    return
leicht()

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
        #später ein schwer() hinzufügen
    else:
        print("falsche eingabe")
        moti()
        


