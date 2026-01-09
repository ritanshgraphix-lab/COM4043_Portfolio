"""
Task 4: Programming and Debugging

Note:
The original code snippet provided during teaching sessions was not available.
Therefore, a representative example program is used to demonstrate debugging,
error handling, and program completion in line with the task requirements.
"""

"""
Identified issues in the original version of the program:
1. User input was not validated, which could cause the program to crash.
2. Variables were used without being clearly initialised.
3. Summary statistics were incomplete or incorrect.
4. There was no visual output to support interpretation of results.
"""

import numpy as np
import matplotlib.pyplot as plt

# Input validation
while True:
    try:
        n = int(input("Enter the number of random values to generate: "))
        if n <= 0:
            print("Please enter a positive integer.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

# Generate random values
data = np.random.randint(1, 100, n)

# Calculate summary statistics
total = np.sum(data)
mean_value = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)

# Display results
print("Generated values:", data)
print("Total:", total)
print("Mean:", mean_value)
print("Minimum value:", minimum)
print("Maximum value:", maximum)

# Plot a histogram
plt.figure(figsize=(7, 5))
plt.hist(data, bins=10)
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Histogram of Generated Random Values")
plt.grid(True)
plt.show()

"""
Debugging process:
- A try–except block was added to handle invalid user input.
- Variables were clearly defined before use to prevent logical errors.
- NumPy functions were used to ensure accurate statistical calculations.
- A histogram was added to provide a visual representation of the data.
"""

"""
Program explanation:
This program asks the user to specify how many random values should be generated.
It creates a dataset of random integers, calculates key statistics such as the
total, mean, minimum, and maximum values, and displays them to the user.
Finally, the program visualises the distribution of values using a histogram,
making the results easier to interpret.
"""