
"""
20 Function Challenges for Algebraists
"""

print("=== 20 ALGEBRAIC FUNCTION CHALLENGES ===")

# Challenge 1: Greeter Function
def welcome_student(name):
    return f"Hello, {name}! Welcome to math class."

# Challenge 2: Perimeter of a Square
def perimeter_of_square(side_length):
    return 4 * side_length

# Challenge 3: Circle Area
def area_of_circle(radius):
    import math
    return round(math.pi * (radius ** 2), 2)

# Challenge 4: Triangle Area
def area_of_triangle(base, height):
    return 0.5 * base * height

# Challenge 5: Pythagorean Theorem
def find_hypotenuse(a, b):
    return (a**2 + b**2) ** 0.5

# Challenge 6: Simple Interest
def calculate_simple_interest(principal, rate, time):
    return principal * rate * time

# Challenge 7: Average of Three Numbers
def average_of_three(a, b, c):
    return (a + b + c) / 3

# Challenge 8: Maximum of Two Numbers
def find_max(num1, num2):
    return max(num1, num2)

# Challenge 9: Power Calculation
def calculate_power(base, exponent):
    return base ** exponent

# Challenge 10: Fraction Simplifier
def simplify_fraction(numerator, denominator):
    import math
    common_divisor = math.gcd(numerator, denominator)
    return numerator // common_divisor, denominator // common_divisor

# Challenge 11: Celsius to Fahrenheit
def celsius_to_fahrenheit(c_temp):
    return (c_temp * 9/5) + 32

# Challenge 12: Feet to Meters
def feet_to_meters(feet):
    return feet * 0.3048

# Challenge 13: Percentage Calculator
def find_percentage(part, whole):
    return (part / whole) * 100

# Challenge 14: Slope of a Line
def find_slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)

# Challenge 15: Distance Between Two Points
def find_distance(x1, y1, x2, y2):
    return ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5

# Challenge 16: Quadratic Formula Solver
def solve_quadratic(a, b, c):
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return "No real roots"
    elif discriminant == 0:
        root = -b / (2*a)
        return root, root
    else:
        root1 = (-b + discriminant**0.5) / (2*a)
        root2 = (-b - discriminant**0.5) / (2*a)
        return round(root1, 2), round(root2, 2)

# Challenge 17: Factorial Calculator
def factorial(n):
    if n == 0:
        return 1
    else:
        res = 1
        for i in range(1, n + 1):
            res *= i
        return res

# Challenge 18: Even Number Check
def is_even(number):
    return number % 2 == 0

# Challenge 19: Prime Number Check
def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False
    return True

# Challenge 20: System of Equations Checker
def is_solution(x, y, eq1, eq2):
    # eq1: (a, b, c) representing ax + by = c
    # eq2: (d, e, f) representing dx + ey = f
    return (eq1[0]*x + eq1[1]*y == eq1[2]) and \
           (eq2[0]*x + eq2[1]*y == eq2[2])

# Print all solutions
if __name__ == "__main__":
    print("\nTesting all 20 challenges:\n")

    print("1.", welcome_student("Alice"))
    print(f"2. Perimeter of square with side 5: {perimeter_of_square(5)}")
    print(f"3. Area of circle radius 7: {area_of_circle(7)}")
    print(f"4. Area of triangle base 10 height 5: {area_of_triangle(10, 5)}")
    print(f"5. Hypotenuse of triangle 3-4-5: {find_hypotenuse(3, 4)}")
    print(f"6. Simple interest on $1000 at 5% for 2 years: {calculate_simple_interest(1000, 0.05, 2)}")
    print(f"7. Average of 10, 20, 30: {average_of_three(10, 20, 30)}")
    print(f"8. Maximum of 15 and 25: {find_max(15, 25)}")
    print(f"9. 2 raised to power 8: {calculate_power(2, 8)}")
    print(f"10. Simplify fraction 8/12: {simplify_fraction(8, 12)}")
    print(f"11. 25°C to Fahrenheit: {celsius_to_fahrenheit(25)}")
    print(f"12. 10 feet to meters: {feet_to_meters(10)}")
    print(f"13. 25 out of 50 as percentage: {find_percentage(25, 50)}")
    print(f"14. Slope between (1,2) and (4,8): {find_slope(1, 2, 4, 8)}")
    print(f"15. Distance between (1,1) and (4,5): {find_distance(1, 1, 4, 5)}")
    print(f"16. Roots of x² - 5x + 6: {solve_quadratic(1, -5, 6)}")
    print(f"17. Factorial of 5: {factorial(5)}")
    print(f"18. Is 7 even? {is_even(7)}")
    print(f"19. Is 17 prime? {is_prime(17)}")
    print(f"20. Is (3,2) solution to system? {is_solution(3, 2, (2, 3, 12), (1, -1, 1))}")

    print("\n🎉 ALL 20 CHALLENGES COMPLETED! 🎉")
