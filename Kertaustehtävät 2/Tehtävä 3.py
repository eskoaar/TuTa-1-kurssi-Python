tuotanto = [120, 150, 90, 180, 160]

def analysoi_tuotanto(lista):
    yhteensa = 0
    for maara in lista:
        yhteensa += maara
    return yhteensa

kokonaismaara = analysoi_tuotanto(tuotanto)
keskiarvo = kokonaismaara / len(tuotanto)

print("määrä:", kokonaismaara)
print("päivätuotanto:", keskiarvo)

#loppuosa tehtävästä liian vaikea