import sys
import math

# Check if user has given command-line arguments
if len(sys.argv) == 4:
    English = int(sys.argv[1])
    Maths = int(sys.argv[2])
    Science = int(sys.argv[3])
    print("User input provided!")
else:
    English = 96
    Maths = 80
    Science = 91

# Store scores in a list
scores = [English, Maths, Science]

# Calculations
total = sum(scores)
avg = total / len(scores)
maximum = max(scores)
minimum = min(scores)

# Display results
print("\n--- Results ---")
print(f"English: {English}, Maths: {Maths}, Science: {Science}")
print(f"Total: {total}")
print(f"Average: {avg:.2f}")
print(f"Maximum score: {maximum}")
print(f"Minimum score: {minimum}")
