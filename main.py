# Create the two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find common guests (intersection)
common_guests = set1.intersection(set2)

# Convert set into list
total_guests = list(common_guests)

print("Total guests to be invited in party are:", len(total_guests))
print("Guest List:", total_guests)
