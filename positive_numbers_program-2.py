# Program to print all positive numbers from a list

def get_positive_numbers(lst):
    return [num for num in lst if num > 0]

# Example inputs (as required)
list1 = [12, -7, 5, 64, -14]
list2 = [12, 14, -95, 3]

print("Input: list1 =", list1)
print("Output:", get_positive_numbers(list1))

print("Input: list2 =", list2)
print("Output:", get_positive_numbers(list2))

# Optional: User input
print("\n--- Try your own list ---")
user_input = input("Enter numbers separated by space: ")
user_list = list(map(int, user_input.split()))

print("Output:", get_positive_numbers(user_list))
