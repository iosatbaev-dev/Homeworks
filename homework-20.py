#1-tapsirma
from ast import Break
from sre_parse import BRANCH


san = 1

while san < 11:
    print(san)
    san += 1

#2-tapsirma
san = 1

while san < 21:
    if san % 2 == 0:
        print(san)
    san += 1

#3-tapsirma
san = 1
while san < 6:
    print(f"{san}-nin' kvadrati:", san ** 2)
    san += 1

#4-taspirma
san = 10

while san > 0:
    print(san)
    san -= 1

#5-tapsirma
san = int(input("San kiritin': "))

while True:
    if san != 0:
        if san % 2 == 0:
            print("Jup san")
            san = int(input("San kiritin': "))
        elif san % 2 != 0:
            print("Toq san")
            san = int(input("San kiritin': "))
    elif san == 0:
        print("Dastur taqtadi!")
        break
    else:
        san = int(input("San kiritin': "))

        
        

#6-tapsirma
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

index = 0
while index < 2:
    print(names[index])
    index += 1

#7-tapsirma
numbers = [5, -3, 8, -1, 10, 4]

index = 0
while index < len(numbers):
    if numbers[index] > 0:
        print(numbers[index])
    index += 1

#8-tapsirma
numbers = [10, 20, 30, 50, 20, 15]

index = 0
jiyindi= 0

while index < len(numbers):
    jiyindi += numbers[index]
    if jiyindi > 100:
        print("Jiyindi 100 den asti!")
        break
    print(jiyindi)
    index += 1


#9-tapsirma

while True:
    print("\n1. Salem")
    print("2. Shigiw \n")

    tanlaw = int(input("Tanlan': "))

    if tanlaw == 1:
        print("\nSalem")
    elif tanlaw == 2:
        print("\nDastur toxtadi!\n")
        break

#10-tapsirma
numbers = [10, -5, 20, 0, 30, -8, 40]

index = 0

while index < len(numbers):
    number = numbers[index]
    index += 1

    if number == 0:
        break
    elif number < 0:
        continue
    
    print(number)
