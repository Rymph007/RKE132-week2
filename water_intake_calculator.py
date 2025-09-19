""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta joonud on. Oletame, et üks klaas on 250ml.
Programm arvutab, mitu protsenti päevanormist on täidetud ja annab tagasisidet. """


#Algus
#Määran eesmärgi 2l ehk 2000ml
#Küsin kasutajalt mitu klaasi vett ta joonud on
#Arvestades, et üks klaas on 250ml, arvutan protsendi päevase eesmärgi täitmisest
#Protsent kuvatakse ekraanil
#Kui protsent on <50, kuvatakse sõnum "Joo rohkem vett..."
#Kui protsent on <100, kuvatakse sõnum "Tubli..."
#Kui protsent ≥100, kuvatakse sõnum "Suurepärane..."
#Lõpp 


goal=2000

klaas=int(input("Mitu klaasi vett oled joonud?:"))

percent=(klaas*250/goal)*100

print(f"{percent}%")

if percent<50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent <100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
