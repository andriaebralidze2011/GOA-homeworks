# 1)

def nb_dig(n, d):
    count = 0

    for k in range(n + 1):
        count += str(k ** 2).count(str(d))

    return count

# 2)

def nb_dig(n, d):
    count = 0

    for k in range(n + 1):
        count += str(k ** 2).count(str(d))

    return count

# 3)

def nb_dig(n, d):
    count = 0

    for k in range(n + 1):
        count += str(k ** 2).count(str(d))

    return count

# 4)

def solve(s):
    if sum(1 for c in s if c.islower()) >= sum(1 for c in s if c.isupper()):
        return s.lower()
    else:
        return s.upper()

# 5)

def factorial(n):
    if n < 0 or n > 12:
        raise ValueError

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

# 6)

def solution(number):
    result = 0
    
    for i in range(number):
        if i % 3 == 0 or i % 5 == 0:
            result += i
        
    return result

# 7)

def spin_words(sentence):
    words = sentence.split()
    result = []

    for word in words:
        if len(word) >= 5:
            result.append(word[::-1])
        else:
            result.append(word)

    return " ".join(result)