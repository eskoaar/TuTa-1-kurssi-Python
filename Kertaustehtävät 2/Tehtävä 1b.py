hinnasto = {"päärynä": 1, "mandariini": 2, "tomaatti": 3}
yhteensa = 0

while True:
    hedelma = input("hedelmä: ").lower()
    if hedelma == "":
        break
    if hedelma in hinnasto:
        print("hinta:", hinnasto[hedelma], "euro")
        yhteensa += hinnasto[hedelma]
    else:
        print("ei ole:")
        if input("lisätäänkö: ").lower() == "k":
            hinta = float(input("hinta: "))
            yhteensa += hinta

print("yhteensä:", yhteensa, "€")
print("uudet hinnat:", hinnasto)