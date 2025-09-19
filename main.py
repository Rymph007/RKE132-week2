""" Kirjutame koos programmi, mis küsib kasutajalt, mis päev on homme (tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna: "tööpäev" või "puhkepäev". """

""" Kui sisestus on "tööpäev", siis kuvatakse ekraanile tekst:
Ma lähen magama, head ööd!
Kui sisestus on "puhkepäev": kuvatakse ekraanile tekst:
Veel üks osa Netflixist! """

#Alusta programmi.
#Küsi kasutajalt: "Mis päev on homme?" (tööpäev/puhkepäev).
#Salvesta vastus muutujasse "day".
#Kui day on võrdne sõnaga tööpäev, siis väljastatakse sõnum "Ma lähen magama, head ööd!"
#kui day on võrdne sõnaga "puhkepäev", siis väljastatakse sõnum "Veel üks osa Netflixist!"
#Kui sisestus ei ole õige, väljastatakse ekraanile: "Vale väärtus".
#Lõpeta programm


""" day=input("Mis päev on homme? (tööpäev/puhkepäev):")
if day=="tööpäev":
    print("Ma lähen magama, head ööd!")
elif day=="puhkepäev":
    print("Veel üks osa Netflixist!")
else:
    print("Vale väärtus") """


#Finantsnõustaja
""" Sa tahad osta endale uue Iphone 17 Pro, aga sa oled otsustanud, et kridiiti sa ei võta. Selle asemel oled sa palganud range ja vastutustundliku finantsnõustaja programmi kujul.
See programm:
- küsib, kui palju sul on praegu raha,
- võrdleb seda iPhone 17 Pro hinnage (näiteks 2500€)
- annab sulle ratsionaalse emotsioonideta soovituse. """

""" print("Teretulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

money=int(input("Kui palju raha sul preagu on?"))

if money<2500:
    print("Sul pole piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money==2500:
    print("Palju õnne, saad osta uue iPhone 17 Pro sularahas!")
else:
    print("Saad osta iPhone 17 Pro ja raha jääb ka üle.") """



#Sammulugaja
""" Sul on eesmärk teha iga päev 10000 sammu. Programm küsib kasutajalt, mitu sammu ta on teinud, arvutab täitmise protsendi ja annab tagasisidet.
- kui protsent < 50: "Alles poolel teel, liigu edasi!"
- kui protsent < 75: "Tubli, oled peaaegu kohal!"
- kui protsent ≥ 100: "Palju õnne, oled oma eesmärgi saavutanud!"
 """

""" goal=10000
steps=int(input("Mitu sammu oled teinud?:"))

percent=(steps/goal)*100

print(f"{percent}%")

if percent<50:
    print("Alles poolel teel, liigu edasi!")
elif percent<75:
    print("Tubli, oled peaaegu kohal!")
elif percent<100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled eesmärgi saavutanud!") """


