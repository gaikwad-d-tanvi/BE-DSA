"""
In an e-commerce system, customer account IDs are stored in a list, and you are tasked with
writing a program that implements the following:
• Linear Search: Check if a particular customer account ID exists in the list.
• Binary Search: Implement Binary search to find if a customer account ID exists,
improving the search efficiency over the basic linear.
"""
# Linear Search Function
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


# Binary Search Function
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Input
n = int(input("Enter the number of customer account IDs: "))

account_ids = []
print("Enter the account IDs:")
for i in range(n):
    account_ids.append(int(input()))

key = int(input("Enter the account ID to search: "))

# Linear Search
result = linear_search(account_ids, key)
if result != -1:
    print(f"\nLinear Search: Account ID found at index {result}")
else:
    print("\nLinear Search: Account ID not found")

# Binary Search
# Binary Search requires a sorted list
sorted_ids = sorted(account_ids)
result = binary_search(sorted_ids, key)

if result != -1:
    print(f"Binary Search: Account ID found at index {result} in the sorted list")
else:
    print("Binary Search: Account ID not found")