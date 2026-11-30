# 1)

def count_sheeps(sheeps):
    result = 0
    
    for sheep in sheeps:
        if sheep:
            result += 1
    
    return result

# 2)

def number(bus_stops):
    result = 0
    
    for array in bus_stops:
        result += array[0] - array[1]
    
    return result

# 3)

def dont_give_me_five(start,end):
    result = 0
    
    for number in range(start, end + 1):
        if "5" not in str(number):
            result += 1
    
    return result

# 4)

def gimme(input_array):
    sorted_array = sorted(input_array)
    
    middle_number = sorted_array[1]
    
    return input_array.index(middle_number)