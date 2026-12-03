# 1) მომხმარებელს შემოატანინეთ მთლიანი მნიშვნელობების რაოპდენობა, შემდეგ შექმენით სია რომელში  for ციკლის გამოყენებით დაამატებთ ვალიდურ მნიშვნელობებს (რიცხვებს) იმ რაოდენობით რაც თავიდან შემოიტანა მომხმარებელმა, თუ რიცხვის დამატებისას არასწორი მნიშვნელობა შემოიტანა მომხმარებელმა ტავიდან მოსთხოვეთ როცა სწორად შემოიტანს გადადით შემდეგ იტერაციაზე.

while True:
    try:
        num = int(input("Enter number: "))
        if num >= 0:
            break
        else:
            print("Please enter positive number!")
    except ValueError:
        print("Value error")

numbers = []

for i in range(num):
    while True:
        try:
            value = int(input(f"Enter {i + 1}'s number: "))
            numbers.append(value)
            break
        except ValueError:
            print("Value error")

print(numbers)

# 2) შექმენით პროგრამა კინოთეატრის ბილეთების გაყიდვისთვის. მომხმარებელს შეეკითხეთ რამდენი ბილეთის შეძენა სურს, შემდეგ for ციკლის გამოყენებით თითოეული ბილეთის მყიდველის ასაკი შეიყვანეთ.

# - გამოიყენეთ try-except, რომ ასაკის შეყვანისას არ მოხდეს პროგრამის შეცდომა.

# - თუ ასაკი არასწორია ან უარყოფითია, თავიდან მოითხოვეთ შეყვანა.

# - 6 წლამდე ბილეთი ღირს 5 ლარი, 6-დან 17 წლამდე — 10 ლარი, ხოლო 18 წლიდან — 15 ლარი.

# - თითოეული ბილეთის ფასები შეინახეთ სიაში.

# ბოლოს გამოიტანეთ თითოეული ბილეთის ფასი და გაყიდული ბილეთების ჯამური თანხა.

while True:
    try:
        tic_damtvleli = int(input("How many tickets do you want to buy?"))
        if tic_damtvleli <= 0:
            print("Please enter a positive number.")
            continue
        break
    except ValueError:
        print("Error Please enter an integer.")

fasi = []

for i in range(1, tic_damtvleli + 1):
    while True:
        try:
            age = int(input(f"Enter the age of buyer N:{i}: "))
            if age < 0:
                print("Age cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid format! Please enter a number.")

    if age < 6:
        price = 5
    elif age <= 17:
        price = 10
    else:
        price = 15

    fasi.append(price)

print("--- Purchased Tickets ---")
for index, price in enumerate(fasi, start=1):
    print(f"Ticket #{index}: {price} GEL")

jami = sum(fasi)
print(f"Total amount to pay: {jami} GEL")