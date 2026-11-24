#1-tapsirma birmebir shigariw

import re
from tkinter import W


fruits = ['apple', 'banan', 'orange', 'kiwi']

for i in range(len(fruits)):
    print(fruits[i])

#2-tapsirma ulken haripte shigariw
names = ['ali', 'vali', 'hasan', 'husan']

for a in range(len(names)):
    print(names[a].upper())

#3-tapsirma bas hariplerin shigariw
cars = ['bmw', 'mers', 'nexia', 'malibu', 'cobalt']

for a in range(len(cars)):
    print(cars[a][0])

#4-tapsirma kishi haripte shigariw
countries = ['UZBEKISTAN', 'RUSSIA', 'TURKEY', 'USA']
for i in range(len(countries)):
    print(countries[i].lower())

#5-tapsirma ati neshe harip ekeniligin shigariw
names = ['ali', 'sardar', 'abdulloh', 'aziz']
for i in range(len(names)):
    print(f"{names[i]} - {len(names[i])} haripten ibarat")

#6-tapsirma range() ozgertiw
animals = ['cat', 'dog', 'lion', 'tiger']
for i in range(0, 4):
    animals[i] = animals[i].upper()

print(animals)

#7-tapsirma atlardi ulken paripte shigariw
names = ['ali', 'vali', 'sardor', 'aziz']
for a in range(0, 4):
    names[a] = names[a].upper()

print(names)

#8-tapsirma tek birinshi haripti ulken qilip shigariw
names = ['ali', 'hasan', 'husan', 'sardor']
for i in range(0, 4):
    names[i] = names[i].capitalize()

print(names)

#9-tapsirma tek jup index de turgan atti aliw
names = ['ali', 'vali', 'hasan', 'husan', 'sardor', 'aziz']
for i in range(0, len(names), 2):
    print(names[i])

#10-tapsirma birinshi ham aqirgi hariplerdi shigariw
animals = ['tiger', 'lion', 'elephant', 'rabbit']
for i in range(len(animals)):
    print(f" {animals[i][0]} - {animals[i][-1]}")

#11-tapsiram harbir sozdin basindagi ham aqirgi haripbin bas harip qiliw
words = ['python', 'pragramming', 'computer', 'developer']
new_words = []
for i in words:
    new = i[0].upper() + i[1:-1] + i[-1].upper()
    new_words.append(new)

print(new_words)

#12-tapsiram
cars = ['bmw', 'nexia', 'malibu', 'cobalt', 'damas']

for i in range(len(cars)):
    cars[i] = cars[i].upper()

print(cars)

#13-tapsirma
name = input("Atinizdi kiriting: ")
number = int(input("Neshe marte shigarayin?: "))

for i in range(number):
    print(name)

#14-tapsiram
miyweler = []
kiritiw_sani = int(input("Neshe miywe kiritpekshisiz?: "))

for i in range(kiritiw_sani):
    miywe = input(f"{int(i) + 1}-miywe ati: ")
    miyweler.append(miywe)

print(miyweler)

#15-tapsirma
renler = []

for i in range(5):
    ren = input(f"{int(i) + 1}-rendi kiriting: ")
    renler.append(ren)
    
for i in range(5):
    print(renler[i])
