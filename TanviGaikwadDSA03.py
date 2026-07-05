"""
In a company, employee salaries are stored in a list as floating-point numbers . Write a  
Python program that sorts the employee salaries in ascending order using the following two 
algorithms:
• Selection Sort : Sort the salaries using the selection sort algorithm. 
• Bubble Sort : Sort the salaries using the bubble sort algorithm.
After sorting the salaries, the program should display top five highest salaries in the company.
"""
# Function for Selection Sort
def selection_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Function for Bubble Sort
def bubble_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# Main Program
n = int(input("Enter the number of employees: "))

salaries = []

print("Enter employee salaries:")
for i in range(n):
    salary = float(input())
    salaries.append(salary)

# Selection Sort
selection_sorted = selection_sort(salaries)
print("\nSalaries after Selection Sort (Ascending):")
print(selection_sorted)

# Bubble Sort
bubble_sorted = bubble_sort(salaries)
print("\nSalaries after Bubble Sort (Ascending):")
print(bubble_sorted)

# Display Top Five Highest Salaries
print("\nTop Five Highest Salaries:")
top_five = bubble_sorted[-5:] if len(bubble_sorted) >= 5 else bubble_sorted
top_five.reverse()  # Display from highest to lowest

for salary in top_five:
    print(salary)