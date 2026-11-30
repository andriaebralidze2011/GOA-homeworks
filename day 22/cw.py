

# print(person["name"])
#print(person.get("surname")) #amit da amit sheidzleba 

# person["age"] = 17  #es anacvlebs mniShvnelobas

# person["city"] = "Tbilisi"  #es amatebs key-s da mnishvneloba


# del person["age"]
#                   # oriveti shegvidzlia erti mnishvnelobisa da keys amogdeba
# person.pop("age")



# if "name" in person:
#     print("saba")         # es gamoitans sabas tu obieqtshi aris "name"
# print(person)

# for value in person.values():
#     print(value)                       # es gamotans mxolod mnishvnelobebs


# print(person.keys())  # es gamoitans mxolod keybs  
# print(person.items())  # es gamoitans masivshi chasmul tuplebs


# for key, value in person.items():
#     print(key)                         # es gamoitans keybsac da mnishvnelobebsac
#     print(value)



#1) შექმენით person ობიექტი სადაც გექნებათ განთავსებული მინიმუმ 5 თქვენთვის სასურველი კუთვნილება, შემდგომ ტერმინალში გამოიტანეთ მთლიანი ობიექტი, მარტო keys, მარტო values და შემდგომ აბსოლიტურად ყველა key და value (.items()).

person = {
    "name": "andria",
    "surname": "ebralidze",
    "age": 15,
    "height": 178,
    "weight": 80
}

print(person)
print(person.keys())
print(person.values())
print(person.items())

# 2) შექმენით ობიექტი სახელად book, მასში გქონდეთ მინიმუმ 5 კუთვნილება, თქვენი დავალებაა, რომ ამ ობიექტში შეცვალოთ რაიმე 2 კუთვნილება და დაამატოთ კიდევ 2 ახალი კუთვნილება, ასევე წაშალეთ რაიმე ერთი კუთვნილება ობიექტიდან, საბოლოოდ ტერმინალში გამოიტანეთ მთლიანი ობიექტი.

book = {
    "title": "Harry Potter",
    "author": "J.K. Rowling",
    "pages": 350,
    "year": 1997,
    "genre": "Fantasy"
}

book["title"], book["pages"], book["language"], book["price"]  = "The Hobbit", 400, "English", 25
book["pages"] = 400

del book["year"]
print(book)