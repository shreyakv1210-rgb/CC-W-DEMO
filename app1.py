from tabulate import tabulate

# Data as a list of lists or list of dictionaries
data = [
    ["Aarav", 28, "Bengaluru"],
    ["Priya", 32, "Mumbai"],
    ["Rohan", 25, "Delhi"]
]
headers = ["Name", "Age", "City"]

# Print as a clean grid (use tablefmt="github" for Markdown)
print(tabulate(data, headers=headers, tablefmt="grid"))
