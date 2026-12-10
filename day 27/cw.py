# 1) შექმენით მასივი სადაც შეინახავთ მინიმუმ 10 რიცხვს, თქვენი დავალებაა, რომ ამ მასივში ყველა რიცხვი გაამრავლოთ ორზე, შემდგომ გაფილტროთ მასივი და დატოვოთ მხოლოდ კენტი რიცხვები. (გამოიყენეთ map და filter)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

res = list(map(lambda number:number * 2, numbers))
result = list(filter(lambda num: num % 2 != 0,res))
print(result)

# 2) მოიყვანეთ kwargs-ის და args-ის გამოყენების მაგალითები.

def numbers(arr,*args):
    print(arr)
    print(args)

numbers([1, 2, 3, 4, 5], "andria", "ebralidze", 15)

def nums(arr,**kwargs):
    print(arr)
    print(kwargs)

nums([1, 2, 3, 4, 5], name = "andria", surname = "ebralidze", age = 15, height = 178)