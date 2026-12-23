import math
from math import sqrt
import json


def readstudent_data(path):
    student = {}
    with open(path, "r",encoding="utf-8-sig") as f:
        for line in f.readlines():
            clean_line = line.replace("\n", "").strip()
            part=clean_line.split(",")
            name =  part[0]
            marks =  part[1:]

            # 1. Create an empty list for the numeric marks
            int_marks =[]

            # 2. Loop over marks, convert each one to int, and append it
            for mark in marks:
               mark =int(mark)
               int_marks.append(mark)

            # 3. Store the name and its marks in the dictionary
            student[name] = int_marks
    return student

def get_max_value(list_values):
    # Return the largest value in the list
    largest=list_values[0]
    for mark in list_values[1:]:
        if largest < mark:
            largest=mark
    return largest
def get_min_value(list_values):
    # Return the smallest value in the list
    smallest=list_values[0]
    for mark in list_values[1:]:
        if smallest > mark:
            smallest=mark
    return smallest

def get_avg(list_values):
    # Return the average: total / count
    total=0
    avg=0
    for mark in list_values:
        total+=mark
        avg=total/len(list_values)
    return avg


def get_max_avg_student(data):
    # Track the best average and the student who has it
    best_avg =0
    best_name = ""
    for name, marks in data.items():
        avg = get_avg(marks)
        # If it's higher than best_avg, update both best_avg and best_name
        if avg > best_avg:
            best_avg = avg
            best_name=name
    return best_name, best_avg

def get_min_avg_student(data):
    worst_avg =101
    worst_name = ""
    for name,marks in data.items():
        avg = get_avg(marks)
        if avg<worst_avg:
            worst_avg = avg
            worst_name = name
    return worst_name, worst_avg



def get_standard_deviation(list_values):
    # Step 1: find the mean
    mean=get_avg(list_values)

    # Steps 2-3: subtract the mean from each value and square it
    total = 0
    for value in list_values:
        total += pow((value-mean),2)

    # Step 4: divide by n (this is the variance)
    variance = total/len(list_values)

    # Step 5: square root

    return math.sqrt(variance)

def sort_values(list_values):
    for i in range(len(list_values)):
        # Assume the smallest is at position i
        min_idx = i
        for j in range(i + 1, len(list_values)):
            if list_values[j] < list_values[min_idx]:
                min_idx = j

        # Swap position i with the smallest found
        temp = list_values[i]  # 1. save the value at i
        list_values[i] = list_values[min_idx]  # 2. put the smallest at i
        list_values[min_idx] = temp  # 3. put the saved value where the smallest was
    return list_values
def get_median(sorted_values):
    n = len(sorted_values)
    middle = n // 2

    if n % 2 == 1:
        # Odd: return the middle element
        return sorted_values[middle]
    else:
        # Even: return the average of the two middle elements
        return( sorted_values[middle] + (sorted_values[middle-1]))/2

def calculate_quartiles(list_values):
        # 1. Sort the values (use your sort_values)
        sorted_values = sort_values(list_values)
        n = len(sorted_values)

        # 2. Q2 is the median of the whole list
        q2 = get_median(sorted_values)

        # 3. Split into lower and upper halves
        lower =sorted_values[:n//2]
        upper = sorted_values[(n+1)//2:]

        # 4. Q1 and Q3 are the medians of each half
        q1 = get_median(lower)  # median of the lower half
        q3 = get_median(upper)  # median of the upper half
        # 5. IQR
        iqr = q3 - q1

        return {"Q1": q1, "Q2": q2, "Q3": q3, "IQR": iqr}


def get_most_frequent_value(list_values):
    counts = {}
    for mark in list_values:
        if mark in counts:
            counts[mark] += 1
        else:
            counts[mark] = 1

    max_count = 0                          # inside the function
    max_mark = ""
    for mark, count in counts.items():
        if count > max_count:
            max_count = count
            max_mark = mark
    return max_mark
def get_max_mark_student(data):
    best_mark = -1
    best_name = ""
    for name, marks in data.items():
        # Highest mark of this student
        student_max = get_max_value(marks)
        if student_max > best_mark:
            best_mark = student_max
            best_name = name
    return best_name, best_mark


def get_min_mark_student(data):
    worst_mark = 101
    worst_name = ""
    for name, marks in data.items():
        # Lowest mark of this student
        student_min = get_min_value(marks)
        if student_min < worst_mark:
            worst_mark = student_min
            worst_name = name
    return worst_name, worst_mark
# ========== Main program ==========
# 1. Read the data
try:
    path = "student_data.txt"
    data = readstudent_data(path)

    # 2. Combine all marks into one list
    all_marks = []
    for marks in data.values():
        all_marks += marks

    # 3. Calculate the results
    max_mark_name, max_mark_value = get_max_mark_student(data)
    max_avg_name, max_avg_value = get_max_avg_student(data)
    min_mark_name, min_mark_value = get_min_mark_student(data)
    min_avg_name, min_avg_value = get_min_avg_student(data)
    quartiles = calculate_quartiles(all_marks)

    # 4. Build the output dictionary
    dict_output = {
        "MaxValue": {
            "student_name": max_mark_name,
            "value": max_mark_value
        },
        "MaxAvg": {
            "student_name": max_avg_name,
            "value": max_avg_value
        },
        "MinValue": {
            "student_name": min_mark_name,
            "value": min_mark_value
        },
        "MinAvg": {
            "student_name": min_avg_name,
            "value": min_avg_value
        },
        "standard_deviation": get_standard_deviation(all_marks),
        "Q1": quartiles["Q1"],
        "Q2": quartiles["Q2"],
        "Q3": quartiles["Q3"],
        "IQR": quartiles["IQR"],
        "most_freq_value": get_most_frequent_value(all_marks)
    }

    # 5. Export to JSON
    with open("output.json", "w") as f:
        json.dump(dict_output, f, indent=4)
        print("Results saved to output.json")
except FileNotFoundError:
    print("File not found:", path)
except ValueError as e:
    print("Invalid mark in file:", e)
except Exception as e:
    print("Unexpected error:", e)