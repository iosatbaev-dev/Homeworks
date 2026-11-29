#1-tapsirma

login = "admin"
if login == "admin":
    print("Xush kelibsiz")
else:
    print("Lofin xate!")

#2-tapsirma
num = -15
if num == 0:
    print("Nol")
elif num > 0:
    print("Ulken")
elif num < 0:
    print("Kishi")

#3-tapsirma
num = 24
if num % 2 == 0:
    print("Jup san")
else:
    print("Taq san")

#4-tapsirma
age = 16
if age <= 12:
    print("Bala")
elif 13 <= age <= 17:
    print("Jas ospirim")
elif 18 <= age <= 59:
    print("Ulken")
elif age >= 60:
    print("Kekse")


#5-tapsirma
txt = "Pragramming"

if len(txt) >= 10:
    print("Uzin tekst")
elif len(txt) >= 5:
    print("Ortasha tekst")
else:
    print("Qisqa tekst")

#6-tapsirma
temp = 28

if temp < 0:
    print("Suwiq")
elif 0 < temp < 20:
    print("Salqin")
elif 20 < temp < 35:
    print("Jilli")
elif temp > 35:
    print("Issi")

#7-tapsirma
fruits = ["Alma", "Anar", "Juzim", "Banan"]

if len(fruits) > 5:
    print("Kop element")
elif 3 < len(fruits) < 5:
    print("Ortasha")
elif len(fruits) < 3:
    print("Kem element")

#8-tapsirma
parol = "python12345"

if len(parol) - 1 > 12:
    print("Kushli parol")
elif len(parol) - 1< 8:
    print("Ortasha parol")
else:
    print("Kushsiz parol")

#9-tapsirma
numbers = [10, 20, 30, 15]

number = sum(numbers)

if number > 100:
    print("Ulken")
elif number > 50:
    print("Ortaasha")
else:
    print("Kishi qosindi")

#10-tapsirma
login = "admin"
parol = "12345"

if login == "admin":
    if parol == "12345":
        print("Xosh kelibsiz")
    else:
        print("Parol naduris")
else:
    print("Login naduris")

#11-tapsirma
product = True
price = 150000

if product == True:
    if price > 100000:
        print("Qimbat o'nim")
    elif price < 100000:
        print("Arzan o'nim")
else:
    print("O'nim joq")

#12-tapsirma
username = "python"
password= "123456"
role = 'admin'

if username == "python":
    if password == "123456":
        if role == "admin":
            print("Admin panel")
        else:
            print("Apiwayi paydalaniwshi")
    else:
        print("Parol naduris")
else:
    print("Paydalaniwshi tabilmadi")

#13-tapsirma
numbers = [2, 5, 8, 11, 14]

for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        print(f"{numbers[i]} - Jup saon")
    else:
        print(f"{numbers[i]} - Taq san")

#14-tapsirma
numbers = [10, -5, 0, 25, -8]

for number in numbers:
    if number > 0:
        print(f"{number} - Musbat")
    elif number < 0:
        print(f"{number} - Manfiy")
    else:
        print(f"{number} - Nol")

#15-tapsirma
fruits = ["alma", "banan", "juzim", "alma"]

for fruit in fruits:
    if fruit == "alma":
        print("Qizil miywe")
    elif fruit == "banan":
        print("Sari miywe")
    else:
        print("Basqa miywe")
#16-tapsirma
names = ['Ali', 'Muhammad', 'Vali', 'Abdulloh']

for name in names:
    if len(name) > 7:
        print(f"{name} - Uzin ism")
    elif len(name) > 4:
        print(f"{name} - Ortasha ism")
    else:
        print(f"{name} - Qisqa ism")

