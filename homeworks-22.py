#1-taapsirma
student = {
    "name": "Ali",
    "age": 17,
    "city": "Tashkent"
}

print(student["name"])

#2-tapsirma

car = {
    "brand": "BMW",
    "year": 2022
}

car["color"] = "blue"
print(car)

#3-tapsirma
person = {
    "name": "Vali",
    "age": 18,
    "city": "Samarkand"
}

person["age"] = 20
print(person)

#4-tapsirma

user = {
    "username": "admin",
    "password": "12345",
    "email": "admin@gmail.com"
}

user.pop("password")
print(user)

#5-tapsirma

fruit = {
    "a": "apple",
    "b": "banana",
    "c": "cherry"
}

for i in fruit:
    print(fruit[i])

#6-tapsirma

grades = {
    "Ali": 80,
    "Vali": 90,
    "Hasan": 70,
    "Husan": 100
}

qiymat = 0
for i in grades:
    qiymat += grades[i]

print(qiymat)

#7-tapsirma

students = {
    "Ali": 75,
    "Vali": 90,
    "Hasan": 65,
    "Husan": 85,
    "Sardor": 95
}

oquwshi = {}

for name in students:
    if students[name] >= 80:
        oquwshi[name] = students[name]

print(oquwshi)
