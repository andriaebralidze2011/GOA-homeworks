# add = lambda a,b: a + b

# print(add(5, 10))



# # x = greet
# # x()
# # print(greet)


# def parent(greet):
#     greet()
    
# def greet():
#         print("Hello")

# parent(greet)

# 7) შექმენით ფუნქციოა სახელად multiply რომელსაც გადაეცემა ერთი პარამეტრი სახელად operation ეს multiply ფუნქცია აბრუნებს 2 * operation(5, 10)

# შემდეგ შექმენით რომელიმე მათემატიკური ფუნქცია add, subtract, divide რომელსაც გადაეცემა 2 პარამეტრი num1, num2

# როდესაც შექმნით ფუნქციას გამოიძახეთ multiply და გადაეცით მეორე ფუნქცია მნიშვნელობად

# საბოლოოდ დაბეჭდეთ multiply ფუნქციიდან დაბრუნებული მნიშნელობა

def multiply(operation):
    return 2 * operation(5, 10)


def add(num1, num2):
    return num1 + num2


result = multiply(add)

print(result)


def filter(arr, func):
    result = []

    for value in arr:
        if func(value):
            result.append(value)

    return result



result = filter([1, 2, 3, 4, 5], lambda num: num % 2 == 0)
print(result)

result = filter(["Luka", "Lukosna", "Valeri", "Nini"], lambda name: len(name) > 4)
print(result)