varasto = {
    "pöytä": 20,
    "tuoli": 50,
    "hylly": 15
}

for tuote, maara in varasto.items():
    print(tuote, ":", maara)

tuote = input("\ntuote: ")
maara = int(input("määrä: "))

if tuote in varasto:
    varasto[tuote] += maara
else:
    varasto[tuote] = maara

print("\nvarasto:")
for t, m in varasto.items():
    print(t, ":", m)