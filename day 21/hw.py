# 2) შექმენით my_map() ფუნქცია, რომელსაც გადაეცემა რიცხვების სია და სხვა ფუნქცია. my_map()-მა უნდა შექმნას ახალი სია და for ციკლის გამოყენებით, გადაცემული ფუნქცია გამოიყენოს სიის თითოეულ ელემენტზე. საბოლოოდ დააბრუნეთ ახალი სია. შეამოწმეთ თქვენი ფუნქცია ისეთი ფუნქციით, რომელიც თითოეულ რიცხვს გაამრავლებს 2-ზე, შემდეგ კი ისეთი ფუნქციით, რომელიც თითოეულ რიცხვს კვადრატში აიყვანს.

def my_map(numbers, function):
    new_list = []

    for num in numbers:
        new_list.append(function(num))

    return new_list


def multiply(num):
    return num * 2


def square(num):
    return num ** 2


numbers = [1, 2, 3, 4, 5]

print(my_map(numbers, multiply))
print(my_map(numbers, square))


# 3) შექმენით my_filter() ფუნქცია, რომელსაც გადაეცემა რიცხვების სია და სხვა ფუნქცია. my_filter()-მა for ციკლის გამოყენებით შეამოწმოს სიის თითოეული ელემენტი გადაცემული ფუნქციის დახმარებით და ახალ სიაში დაამატოს მხოლოდ ის ელემენტები, რომლებზეც ფუნქცია True-ს დააბრუნებს. საბოლოოდ დააბრუნეთ ახალი სია. შეამოწმეთ თქვენი ფუნქცია ისეთი ფუნქციით, რომელიც დატოვებს მხოლოდ ლუწ რიცხვებს, შემდეგ კი ისეთი ფუნქციით, რომელიც დატოვებს მხოლოდ 10-ზე მეტ რიცხვებს.

def my_filter(numbers, function):
    new_list = []

    for num in numbers:
        if function(num):
            new_list.append(num)

    return new_list


def even(num):
    return num % 2 == 0


def greater(num):
    return num > 10


numbers = [2, 5, 8, 12, 15, 20]

print(my_filter(numbers, even))
print(my_filter(numbers, greater))

# 4) შექმენით lambda ფუნქცია, რომელსაც გადაეცემა ორი რიცხვი და დააბრუნებს მათ ჯამს. მომხმარებელს შემოატანინეთ ორი რიცხვი და გამოიყენეთ შექმნილი lambda ფუნქცია მათი შეკრებისთვის.

add = lambda num1, num2: num1 + num2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(add(num1, num2))

# 5) შექმენით lambda ფუნქცია, რომელსაც გადაეცემა სიტყვა და დააბრუნებს ამ სიტყვის სიმბოლოების რაოდენობას. შექმენით სიტყვების სია, რომელშიც მინიმუმ 5 სიტყვი იქნება და lambda ფუნქციის გამოყენებით თითოეული სიტყვის სიგრძე შეამოწმეთ. დაბეჭდეთ თითოეული სიტყვა და მისი სიმბოლოების რაოდენობა.

length = lambda word: len(word)

words = ["apple", "banana", "orange", "grape", "melon"]

for word in words:
    print(word, length(word))

# 6) შექმენით lambda ფუნქცია, რომელსაც გადაეცემა რიცხვი და დააბრუნებს ამ რიცხვის კვადრატს. მომხმარებელს შემოატანინეთ 5 რიცხვი და lambda ფუნქციის გამოყენებით დაბეჭდეთ თითოეული რიცხვის კვადრატი.

square = lambda num: num ** 2

for i in range(5):
    num = int(input("Enter number: "))
    print(square(num))

# 7) შექმენით lambda ფუნქცია, რომელსაც გადაეცემა ორი რიცხვი და დააბრუნებს მათ შორის დიდ რიცხვს. მომხმარებელს შემოატანინეთ ორი რიცხვი და დაბეჭდეთ lambda ფუნქციის მიერ დაბრუნებული შედეგი.

maximum = lambda num1, num2: max(num1, num2)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(maximum(num1, num2))

# 8) შექმენით lambda ფუნქცია, რომელსაც გადაეცემა სიტყვა და დააბრუნებს მის პირველ სიმბოლოს. შექმენით მინიმუმ 5 სიტყვისგან შემდგარი სია და lambda ფუნქციის გამოყენებით დაბეჭდეთ თითოეული სიტყვის პირველი სიმბოლო.

first_letter = lambda word: word[0]

words = ["apple", "banana", "orange", "grape", "melon"]

for word in words:
    print(first_letter(word))