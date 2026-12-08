
"""
Filename: datacleaner.py
Author: <Hensel, Oliver>
Created: <12/8/2026>
Instructor: Burgess

"""





raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]

# Create three empty lists
booleans = []
numbers = []
strings = []

# Iterate through raw_data using a for loop
for i in range(len(raw_data)):
    item = raw_data[i]

    # 1. Check for booleans first
    if isinstance(item, bool):
        booleans.append(item)

    # 2. Check for integers or floats and convert to float
    elif isinstance(item, (int, float)):
        numbers.append(float(item))

    # 3. Check for strings
    elif isinstance(item, str):
        strings.append(item)

# Print the results
print("Booleans:", booleans)
print("Numbers:", numbers)
print("Strings:", strings)