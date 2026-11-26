#1-rapsirma

from operator import le


age = int(input("Jasin neshede?: "))
if age >= 18:
    print("Siz erjetkensiz")
else:
    print("Siz erjetpegensiz!")

#2-tapsirma
password = input("Paroldi kiritin': ")
if password == "python123":
    print("Xosh keldin'iz!")
else:
    print("Porol naduris")

#3-tapsirma
price = int(input("Mahsulot narxini kiriting: "))
print(f"Chegrma: {price} so'm")
if price > 50_000:
    print(f"Umumiy narx: {int(price * 0.90)} so'm")
else:
    print(f"Umumiy narx: {price} som")

#4-tapsirma
km = int(input("Araliq kiritn'iz: "))
price1 = 3000
price2 = 2000

if km > 10:
    print(f"1 km bahasi: {price1} sum")
    print(f"Uliwma bahasi: {km * price1} sum")
else:
    print(f"1 km bahasi: {price2} sum")
    print(f"Uliwma bahasi: {km * price2} sum")

#5-tapsirma
price = int(input("Buyrtpa bahasi: "))
zakaz = 15_000

if price > 100_000:
    print("Jetkerip beriw biypul!")
else:
    print(f"Jetkerip beriw: {zakaz} sum")
    print(f"Ja'mi to'lem: {price + zakaz} sum")

#6-tapsirma
ball = int(input("Ballin'izdi kiritin'iz: "))

if 90 <= ball <= 100:
    print("Zor")
elif 75 <= ball <= 89:
    print("Jaqsi")
elif 60 <= ball <= 74:
    print("Boladi")
elif 0 <= ball <= 59:
    print("Jaman")
else:
    print(f"{ball} bunday bal joq, 0 den 100 ge deyin ball")

#7-tapsirma
transportlar = ["Avtobus", "Metro", "Taksi", "Velosiped"]
bahasi = [2000, 1700, 15000, 1000]
print("==== TRANSPORT TANLAW ====")
for i in range(len(transportlar)):
    print(f"{int(i) + 1} {transportlar[i]}")

tanlaw = int(input("Transport tanlan': "))
tanladi = tanlaw - 1

if tanlaw == 1:
    print(f"Siz {transportlar[tanladi]} transportin tanladin'iz")
    print(f"Bahasi: {bahasi[tanladi]}")
elif tanlaw == 2:
    print(f"Siz {transportlar[tanladi]} transportin tanladin'iz")
    print(f"Bahasi: {bahasi[tanladi]}")
elif tanlaw == 3:
    print(f"Siz {transportlar[tanladi]} transportin tanladin'iz")
    print(f"Bahasi: {bahasi[tanladi]}")
elif tanlaw == 4:
    print(f"Siz {transportlar[tanladi]} transportin tanladin'iz")
    print(f"Bahasi: {bahasi[tanladi]}")

#8-tapsirma
miyweler = ["alma", "banan", "juzim", "anar", "shaftali"]
miywe = input("Miywe atin kiritin'iz: ")

if miywe in miyweler:
    print(f"{miywe} royxatta bar!")
else:
    print(f"{miywe} miywesi royxatta joq eken!")

#9-tapsirma
oqiwshilar = ["Ali", "Vali", "Sardor", "Malika", "Madina"]
name = input("Oqiwshi atin kiritin': ")

if name in oqiwshilar:
    print("Oqiwshi royxatta bar!")
    print(f"Birinshi harifi: {name[0]}")
else:
    print("Bul oqiwshi royxatta joq!")

#10-tapsirma
numbers = [12, 5, 8, 17, 20, 3, 10, 7]

for number in numbers:
    if number % 2 == 0:
        print(f"{number} - jup san")
    else:
        print(f"{number} - taq san")

# 11-tapsirma

numbers = [2, 5, 8, 11, 14, 17]
new_numbers = []

for i in range(len(numbers)):
    if numbers[i] <= 10:
        numbers[i] = numbers[i] * 2
    else:
        numbers[i] = numbers[i] + 5

print(numbers)

#12-tapsirma
products = ["Go'sh", "Nan", "Sut", "Mayek", "Gurish"]
prices = [90_000, 4_000, 12_000, 1_800, 15_000]

for i in range(len(products)):
    print(f"{int(i) + 1}. {products[i]} - {prices[i]}")

choes = int(input("Qaysi o'nim kerek? ")) - 1
sani = int(input(f"{products[choes]} neshewi kerek? "))
summasi = prices[choes] * sani

print(f"""
O'nim: {products[choes]}
Sani: {sani}
Jami summasi: {summasi}
""")

#13-tapsirma
products = ["Nan", "Sut", "Go'sh", "Alma", "Banan"]
prices = [4_000, 12_000, 90_000, 8_000, 15_000]

onim = input("Qanday o'nim kerek? ")
for i in range(1):
    if onim in products:
        a = int(input(f"{onim} neshewi kerek? "))
        b = products.index(onim)
        print(f"""
Ja'mi summa: {prices[b] * a}
        """)
    else:
        print("Bunday o'nim joq!")

#14-tapsirma
grades = [
    [5, 4, 3],
    [4, 5, 5],
    [3, 2, 4]
]

for i in range(len(grades)):
    for a in range(len(grades[i])):
        grades[0[0] = 4
        grades[1][1] = 4
        grades[1][2] = 4
        grades[2][1] = 3

print(grades)

# 15-tapsirma
products = [
    ["Nan", 4_000, 10],
    ["Sut", 12_000, 5],
    ["Go'sh", 90_000, 2],
    ["Alma", 8_000, 0]
]

for product in products:
    onim_ati = product[0]
    bahasi = product[1]
    sani = product[2]

    if sani < 5:
        print(f"""{onim_ati}: ({sani} dana)
Status: Az qalǵan""")
    else:
        print(f"""{onim_ati}: ({sani} dana)
Status: Jetkilikli""")
