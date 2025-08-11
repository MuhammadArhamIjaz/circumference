import math  # Import math for pi

# Function to calculate the area of a circle
def area_of_circle(radius):
    """Return the area of a circle given the radius."""
    return math.pi * (radius ** 2)

# Take radius input from the user
radius = float(input("Enter the radius of the circle: "))

# Calculate area using the function
area = area_of_circle(radius)

# Display result with f-string
print(f"The area of the circle with radius {radius} is {area:.2f}")
