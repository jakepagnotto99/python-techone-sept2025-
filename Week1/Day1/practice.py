# Practice file for Week1/Day1

# Syntax rules & indentation
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    sum_ = a + b
    return sum_

# Comments
# This is a single-line comment
"""
This is a multi-line comment
"""

# Variables & naming conventions
user_age = 25
MAX_CONNECTIONS = 10
first_name = "Jake"
is_active_user = True

# Primitive data types
an_int = 7
a_float = 3.14
a_str = "Python"
a_bool = False
zero_int = int()
empty_str = str()

# Type conversions
as_int = int(3.99)
as_float = float("2.5")
as_str = str(123)
as_bool1 = bool(0)
as_bool2 = bool("non-empty")
num_text = "42"
num_text_to_int = int(num_text)

# Arithmetic operators
x, y = 9, 4
add_result = x + y
sub_result = x - y
mul_result = x * y
true_div = x / y
floor_div = x // y
mod = x % y
power = x ** y
area_circle = 3.14159 * (2 ** 2)

# Assignment operators
counter = 0
counter += 5
counter *= 2
counter -= 3
counter **= 2

# String methods
text = "  hello world  "
lowered = text.lower()
uppered = text.upper()
titled = text.title()
stripped = text.strip()
weird = "PyThOn  "
normalized = weird.strip().lower()

# String slicing and indexing
s = "abcdef"
first_char = s[0]
last_char = s[-1]
slice_mid = s[1:4]
every_other = s[::2]
reversed_s = s[::-1]

# String formatting
name = "Jake"
score = 95.5
fstr = f"{name} scored {score:.1f} points."
fmt = "{} scored {:.1f} points.".format(name, score)
pct = "%s scored %.1f points." % (name, score)
city, temp = "Savannah", 88.456
weather_line = f"Today in {city}, it's {temp:.0f}°F"

# Boolean expressions
a, b = 5, 8
is_less = a < b
equal_check = (a + 3) == b
non_empty_check = bool("x") and not bool("")

# Truthy / Falsy
truthy_example = [1, 2, 3]
falsy_example = []
maybe_name = ""
name_status = "has name" if maybe_name else "no name"

# Comparison operators
c1 = 10 == 10
c2 = 10 != 5
c3 = 3 <= 2
c4 = 7 >= 7
c5 = "a" < "b"

# Logical operators
age = 21
has_id = True
can_enter = (age >= 21) and has_id
needs_parent = (age < 18) or not has_id
ready = True
has_funds = False
can_purchase = ready and (has_funds or age > 25)

# Conditional statements
score = 88
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C or below"

if first_name.lower().startswith("j"):
    starts_with_j = True
else:
    starts_with_j = False

# Ternary operator
is_even = "even" if (a % 2 == 0) else "odd"
access_msg = "Welcome" if can_enter else "Denied"

# Nested conditions
temp_f = 72
if temp_f > 32:
    if temp_f < 85:
        comfort = "comfortable"
    else:
        comfort = "hot"
else:
    comfort = "freezing"

if has_id:
    if age >= 21:
        bar_status = "serve"
    else:
        bar_status = "no serve"
else:
    bar_status = "no id"

# Error handling
try:
    val = int("123")
    risky = 10 / 2
except (ValueError, ZeroDivisionError) as e:
    val = None
    risky = None
    error_msg = f"Handled error: {e}"
else:
    error_msg = "No errors occurred"
finally:
    finally_msg = "Cleaning up."

def safe_div(n, d):
    try:
        return n / d
    except ZeroDivisionError:
        return float("inf")

# While loops
n = 0
while n < 3:
    n += 1

countdown = 3
while countdown > 0:
    countdown -= 1

# Loop control
nums = [1, 2, 3, 4, 5]
first_even = None
for num in nums:
    if num % 2 == 0:
        first_even = num
        break

evens = []
for num in nums:
    if num % 2 != 0:
        continue
    evens.append(num)

sum_until_over_ten = 0
for num in nums:
    sum_until_over_ten += num
    if sum_until_over_ten > 10:
        break

# Nested loops
pairs = []
for i in range(3):
    for j in range(2):
        pairs.append((i, j))

grid = []
for row in range(2):
    row_vals = []
    for col in range(3):
        row_vals.append(row * col)
    grid.append(row_vals)

# Lists: creation, indexing, iteration

# Creation
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Indexing
first_fruit = fruits[0]        # "apple"
last_fruit = fruits[-1]        # "cherry"
second_number = numbers[1]     # 2
mixed_item = mixed[2]          # 3.14

# Iteration
for fruit in fruits:
    print("Fruit:", fruit)

for i in range(len(numbers)):
    print("Index", i, "->", numbers[i])

# Custom examples
colors = ["red", "green", "blue"]
colors.append("yellow")         # add item
colors[1] = "dark green"        # update item
for color in colors:
    print("Color:", color)

