name = input("Mis on su perekonnanimi? ")
gender = input("Mis on su sugu ('m' või 'n')? ")
if gender == "m":
    print(f"Tere härra, {name}!" )
elif gender =="n":
    print(f"Tere, proua {name}!")
else:
    print(f"Tere tulemast, {name}!(sugu ei olegi tähtis).")
