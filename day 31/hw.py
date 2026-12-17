# 2) 

def two_oldest_ages(ages):
    ages.sort()
    return ages[-2:]

# 3) 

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