# 2) შექმენით პროგრამა, რომელიც მომხმარებელს სთხოვს ასაკის შეყვანას. გამოიყენეთ try და except, რათა პროგრამა გაუმკლავდეს იმ შემთხვევას, როდესაც მომხმარებელი რიცხვის ნაცვლად სხვა ტიპის მნიშვნელობას შეიყვანს.

# გამოიყენეთ raise, რათა შეამოწმოთ, რომ ასაკი არ იყოს უარყოფითი ან 120-ზე მეტი. თუ ასაკი ვალიდურია, else ბლოკის საშუალებით გამოიტანეთ შესაბამისი შეტყობინება. finally ბლოკში კი ყოველთვის გამოიტანეთ ტექსტი: "პროგრამა დასრულდა!".

while True:
    try:
        age = int(input("please enter your age: "))
        if age < 0 or age > 120:
            raise ValueError("Invalid age")
    except ValueError:
        print("ValueError")
    else:
        print(f"your age is {age}")
    finally:
        print("proggrame finished")
    break

# 3) შექმენით პროგრამა, რომელიც მომხმარებელს სთხოვს შეიყვანოს 5 რიცხვი. თითოეული რიცხვი შეინახეთ სიაში.

# გამოიყენეთ try და except, რათა გაუმკლავდეთ არასწორად შეყვანილ მონაცემებს. თუ მომხმარებელი რიცხვის ნაცვლად სხვა მნიშვნელობას შეიყვანს, გამოიყენეთ raise, რათა შეიქმნას ValueError შესაბამისი შეტყობინებით.

# თუ ყველა რიცხვი სწორად არის შეყვანილი, else ბლოკში გამოითვალეთ და გამოიტანეთ სიის ყველა ელემენტის საშუალო არითმეტიკული.

# finally ბლოკში ყოველთვის გამოიტანეთ შეტყობინება: "მონაცემების შემოწმება დასრულებულია!".

numbers = []

try:
    for i in range(5):
        try:
            num = int(input(f"Enter number {i + 1}: "))
        except ValueError:
            raise ValueError("Please enter a number.")
        numbers.append(num)

except ValueError:
    print("please enter valid value")

else:
    print("Average:", sum(numbers) // len(numbers))

finally:
    print("მონაცემების შემოწმება დასრულებულია!")

# 4) შექმენით მაღაზიის ინვენტარის მართვის პროგრამა.

# პროგრამაში შექმენით ლექსიკონი (dictionary), რომელშიც შეინახავთ პროდუქტების დასახელებებსა და მათ რაოდენობებს. მაგალითად:

# - "Laptop": 5
# - "Phone": 10
# - "Tablet": 3
# - "Headphones": 8

# შექმენით ფუნქცია sell_product(), რომელსაც გადაეცემა პროდუქტის დასახელება და გასაყიდი რაოდენობა.

# ფუნქციამ უნდა შეამოწმოს შემდეგი პირობები:
# - თუ პროდუქტი ლექსიკონში არ არსებობს, გამოიყენეთ raise, რათა შეიქმნას KeyError.
# - თუ მომხმარებელმა შეიყვანა 0 ან უარყოფითი რაოდენობა, გამოიყენეთ raise ValueError.
# - თუ მოთხოვნილი რაოდენობა საწყობში არსებულ რაოდენობაზე მეტია, გამოიყენეთ raise ValueError.
# - თუ ყველა პირობა დაკმაყოფილებულია, შეამცირეთ პროდუქტის რაოდენობა ლექსიკონში.

# პროგრამაში გამოიყენეთ try, except, else და finally ბლოკები.

# else ბლოკში გამოიტანეთ შეტყობინება, რომ პროდუქტი წარმატებით გაიყიდა.

# finally ბლოკში ყოველთვის გამოიტანეთ შეტყობინება, რომ გაყიდვის ოპერაცია დასრულებულია.

# პროგრამამ უნდა მისცეს მომხმარებელს შესაძლებლობა, გაყიდოს პროდუქტები რამდენჯერმე (while ციკლის გამოყენებით). მომხმარებელმა უნდა შეძლოს პროგრამის დასრულება სპეციალური ბრძანების შეყვანით.

# პროგრამის დასრულებისას გამოიტანეთ საწყობში დარჩენილი პროდუქტებისა და მათი რაოდენობების სრული სია.
 
inventory = {
    "Laptop": 5,
    "Phone": 10,
    "Tablet": 3,
    "Headphones": 8
}


def sell_product(product, quantity):
    if product not in inventory:
        raise KeyError("Product not found")

    if quantity <= 0:
        raise ValueError("Invalid quantity")

    if quantity > inventory[product]:
        raise ValueError("Not enough products in stock")

    inventory[product] -= quantity

while True:
    product = input("Enter product name (or 'exit' to stop): ")

    if product == "exit":
        break

    try:
        quantity = int(input("Enter quantity: "))
        sell_product(product, quantity)

    except (KeyError, ValueError) as e:
        print(e)

    else:
        print("Product sold successfully!")

    finally:
        print("Sale operation completed.")

print("Remaining inventory:")
for product, quantity in inventory.items():
    print(product, quantity)