goal=2000
glass_ml=250
glass=int(input("Mitu klaasi vett oled juba joonud?"))

percent=((glass*glass_ml)/goal)*100

if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")