# Problem 1
# Lists for days and sales
week_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
sale_list = [50, 75, 150, 125, 100]

# Find max sales and its index
max_sales = max(sale_list)
max_index = sale_list.index(max_sales)

# Output
print(f"The Max sales is $ {max_sales}")
print(f"The Max sales day is {week_list[max_index]}")

# Problem 2
numbers = []

# Input loop with sentinel 0
value = float(input("Enter value (or 0 to end): "))
while value != 0:
    numbers.append(value)
    value = float(input("Enter value (or 0 to end): "))

# Display list
print(numbers)

# Only compute range if list not empty
if numbers:
    num_range = max(numbers) - min(numbers)
    print(f"Range= {num_range}")
else:
    print("No values were entered.")
