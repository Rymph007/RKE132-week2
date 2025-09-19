""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu ("m" või "n").
Programm tervitab kasutajat vastavalt soole:
-kui kasutaja valib "m", väljasta. "Tere härra perekonnanimi!"
-kui kasutaja valib "n", väljasta: "Tere proua perekonnanimi!"
-kui kasutaja sisestab midagi muud, väljasta: "Tere tulemast, perekonnanimi! (sugu ei ole tähtis)"
 """


#Algus
#Küsi kasutajalt sugu (kas mees "m" või naine "n")
#Küsi kasutajalt nimi
#Salvesta väärtused muutujatesse
#Kui kasutaja on mees, kuva tervitus "Tere, härra [nimi]"
#Kui kasutaja on naine, kuva tervitus "Tere, proua [nimi]"
#Kui kasutaja sisestab midagi muud peale "m" või "n", kuva tervitus "Tere tulemast, [nimi]"
#Lõpp



sugu=input("Kas te olete mees (m) või naine (n)?:")

nimi=input("Mis on teie perekonnanimi?:")

if sugu=="m":
    print("Tere, härra " + nimi + "!")

elif sugu=="n":
    print("Tere, proua " + nimi + "!")

else:
    print("Tere tulemast, " + nimi + "!")
