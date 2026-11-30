# 2) დაწერეთ პროგრამა, რომელიც მომხმარებელს შეაყვანინებს 10 რიცხვს და list comprehension-ის გამოყენებით შექმნის ახალ სიას, სადაც მხოლოდ ლუწი რიცხვები იქნება. ბოლოს გამოიტანეთ მიღებული სია ეკრანზე.

numbers = []

for i in range(10):
    num = int(input("Enter a number: "))
    numbers.append(num)

even_numbers = [num for num in numbers if num % 2 == 0]

print(even_numbers)

# 3) შექმენით პროგრამა, რომელიც შეიცავს სიტყვების სიას. list comprehension-ის გამოყენებით შექმენით ახალი სია, სადაც თითოეული სიტყვა იქნება დიდი ასოებით (uppercase). ბოლოს გამოიტანეთ ახალი სია.

words = ["apple", "banana", "orange", "grape", "melon"]

uppercase_words = [word.upper() for word in words]

print(uppercase_words)

# 4) დაწერეთ პროგრამა, რომელიც მომხმარებელს შეაყვანინებს ორ რიცხვს და გაყოფის ოპერაციას შეასრულებს. გამოიყენეთ try except, რათა თავიდან აიცილოთ შეცდომა, თუ მომხმარებელი რიცხვის ნაცვლად ტექსტს შეიყვანს ან მეორე რიცხვი იქნება 0. შეცდომის შემთხვევაში გამოიტანეთ შესაბამისი შეტყობინება, ხოლო სწორად შეყვანის შემთხვევაში — გაყოფის შედეგი.

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print(num1 / num2)

except:
    print("Something went wrong")

# 5) შექმენით პროგრამა, რომელიც მომხმარებელს შეაყვანინებს მის ასაკს (age) და შეინახავს მას რიცხვად. გამოიყენეთ try except, რათა პროგრამამ გაუმკლავდეს შემთხვევას, როდესაც მომხმარებელი რიცხვის ნაცვლად სხვა ტიპის მონაცემს შეიყვანს. თუ შეყვანა სწორია, გამოიტანეთ რამდენი წლის იქნება მომხმარებელი 5 წლის შემდეგ, ხოლო თუ არასწორია, გამოიტანეთ შესაბამისი შეტყობინება.

try:
    age = int(input("Enter your age: "))

    print("Your age after 5 years will be:", age + 5)

except:
    print("Please enter a number")