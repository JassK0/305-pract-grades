import matplotlib.pyplot as plt
import glob
import re
import numpy as np


# folder_path = "/Users/jasskahlon/Desktop/Projects/305-pract-grades/makeup-grades/*.txt"
folder_path = "/Users/jasskahlon/Desktop/Projects/305-pract-grades/grades/*.txt"

def getAvg(grade, count):
    return grade/count


def output(folder_path):
    results = []
    count = 0
    for filename in glob.glob(folder_path):
        with open(filename, 'r') as file:
            text = file.read()
            
            match_line = re.search(r'Your total score:\s*([0-9]*\.?[0-9]+)', text, re.IGNORECASE)
            if match_line:
                results.append(f"{filename} -> {match_line.group(1)}")
                count += 1
            else:
                print(f"{filename} -> NO SCORE FOUND")
    return results, count

def allGrades(lines):
    grades = []
    for line in lines:
        parts = line.split("->")     # separate path and grade
        grade = float(parts[1].strip())    # extract grade, remove spaces
        grades.append(grade)
    return grades

def countSection(down,up,lst):
    count = 0
    for grade in lst:
        if grade <= up and grade >= down:
            count+= 1
    return count
        
    
          
          
          
            
def main():
    lines = output(folder_path)[0]   # this should be a list of lines
    test_count = output(folder_path)[1]
    gradeList = allGrades(lines)
    range = countSection(50,100,gradeList)
    # print(range,test_count)
    
    
    binstext = ['0-9', '10-19', '20-29', '30-39', '40-49',
        '50-59', '60-69', '70-79', '80-89', '90-100']
    bins = [(0,9), (10,19), (20,29), (30,39), (40,49),
            (50,59), (60,69), (70,79), (80,89), (90,100)]

    counts = [countSection(down, up, gradeList) for down, up in bins]

    
    for i, v in enumerate(counts):
        plt.text(i,v + 1, str(v), ha='center')
    # Create the histogram
    plt.bar(binstext,counts)

    # Add labels and a title for clarity
    plt.xlabel("Grade Ranges")
    plt.ylabel("Student Count")
    plt.title(f"Distribution of Grades For CPS 305 Practicum 2 (N = {test_count})")

    # Display the plot
    plt.show()


           
    
main()