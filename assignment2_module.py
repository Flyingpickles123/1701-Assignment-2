# Felix Lee
# 1701
# Assignment 2 Part 2 



##Returns the mean of a list of numbers
def mean(values:list)->float:
    total: float = 0.0
    i = 0 
    while i<len(values):
        total = total + values[i]
        i = i + 1
    return total / len(values)

##Returns the median of a list
def median(values: list) -> float:
    temp: list = values[:]     
    temp = sorted(temp)
    n: int = len(temp)
    if n % 2 == 1:
        mid: int = n // 2
        return float(temp[mid])
    else:
        mid1: int = n // 2 - 1
        mid2: int = n // 2
        return (temp[mid1] + temp[mid2]) / 2.0

#Asks user for AQI and returns a list of ints if valid.
def get_current_data(locations:list)->list:
    results: list = []
    i: int = 0
    while i < len(locations):
        prompt: str = "Enter current AQI for " + locations[i] + ": "
        valid: bool = False
        while valid == False:
            user_input: str = input(prompt).strip()
            if user_input.lstrip('-').isdigit():
                value: int = int(user_input)
                results.append(value)
                valid = True
            else:
                print("Invalid. Please enter an integer (e.g., 73).")
        i = i + 1
    return results

#Returns highest AQI values locations
def two_worst(locations: list, values: list) -> list:
    loc_copy: list = locations[:]
    val_copy: list = values[:]
    worst: list = []
    repeat: int = 0
    while repeat < 2 and len(val_copy) > 0:
        max_index: int = 0
        j: int = 1
        while j < len(val_copy):
            if val_copy[j] > val_copy[max_index]:
                max_index = j
            j = j + 1
        worst.append(loc_copy[max_index])
        val_copy.pop(max_index)
        loc_copy.pop(max_index)

        repeat = repeat + 1
    return worst

#Returns the percentage of values less than 50
def percent_good(values: list) -> float:
    count: int = 0
    i: int = 0
    total: int = len(values)

    while i < total:
        if values[i] <= 50:
            count = count + 1
        i = i + 1

    percent: float = (count / total) * 100.0
    return percent