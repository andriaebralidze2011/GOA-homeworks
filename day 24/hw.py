# 1)

def capitals(word):
    result = []

    for i in range(len(word)):
        if word[i].isupper():
            result.append(i)

    return result

# 2)

def small_enough(array, limit):
    for number in array:
        if number > limit:
            return False
    return True

# 3)

# ?

# 4)

def two_oldest_ages(ages):
    ages.sort()
    return ages[-2:]

# 5)

def check_exam(arr1, arr2):
    score = 0

    for i in range(len(arr1)):
        if arr2[i] == "":
            score += 0
        elif arr1[i] == arr2[i]:
            score += 4
        else:
            score -= 1

    return max(score, 0)