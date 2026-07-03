"""
Write a Python program to manage the borrowing records of books in a library. Implement
the following functionalities:
• Compute the average number of books borrowed by all library members.
• Find the book with the highest and lowest number of borrowings in the library.
• Count the number of members who have not borrowed any books (denoted by a
borrow count of 0).
• Display the most frequently borrowed book (i.e., the mode of borrow counts).
After performing, determine the time and Space complexity of each operation.
"""

from collections import Counter

# Input
n = int(input("Enter the number of books: "))

borrow_counts = []

for i in range(n):
    count = int(input(f"Enter borrow count for Book {i + 1}: "))
    borrow_counts.append(count)

# 1. Average number of books borrowed
average = sum(borrow_counts) / n
print("\nAverage borrow count:", average)

# 2. Book with highest and lowest borrowings
highest = max(borrow_counts)
lowest = min(borrow_counts)

highest_book = borrow_counts.index(highest) + 1
lowest_book = borrow_counts.index(lowest) + 1

print(f"Book {highest_book} has the highest borrowings ({highest}).")
print(f"Book {lowest_book} has the lowest borrowings ({lowest}).")

# 3. Count members/books with zero borrowings
zero_count = borrow_counts.count(0)
print("Number of books with zero borrowings:", zero_count)

# 4. Most frequently occurring borrow count (Mode)
frequency = Counter(borrow_counts)
mode = max(frequency, key=frequency.get)

print("Most frequently occurring borrow count (Mode):", mode)