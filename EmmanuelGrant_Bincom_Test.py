import random
from collections import Counter

colors_by_day = {
    "MONDAY": [
        "GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "BLUE",
        "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE",
        "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"
    ],
    "TUESDAY": [
        "ARSH", "BROWN", "GREEN", "BROWN", "BLUE", "BLUE", "BLEW",
        "PINK", "PINK", "ORANGE", "ORANGE", "RED", "WHITE", "BLUE",
        "WHITE", "WHITE", "BLUE", "BLUE", "BLUE"
    ],
    "WEDNESDAY": [
        "GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "RED",
        "YELLOW", "ORANGE", "RED", "ORANGE", "RED", "BLUE", "BLUE",
        "WHITE", "BLUE", "BLUE", "WHITE", "WHITE"
    ],
    "THURSDAY": [
        "BLUE", "BLUE", "GREEN", "WHITE", "BLUE", "BROWN", "PINK",
        "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE",
        "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"
    ],
    "FRIDAY": [
        "GREEN", "WHITE", "GREEN", "BROWN", "BLUE", "BLUE", "BLACK",
        "WHITE", "ORANGE", "RED", "RED", "RED", "WHITE", "BLUE",
        "WHITE", "BLUE", "BLUE", "BLUE", "WHITE"
    ]
}

def normalize_color(color):
    if color == "BLEW":
        return "BLUE"
    if color == "ARSH":
        return "ASH"
    return color

all_colors = []
for day in colors_by_day:
    for color in colors_by_day[day]:
        all_colors.append(normalize_color(color))

color_count = Counter(all_colors)

# Number 1
average_frequency = sum(color_count.values()) / len(color_count)
mean_color = min(color_count, key=lambda color: abs(color_count[color] - average_frequency))

# Number 2
most_worn_color = color_count.most_common(1)[0][0]

# Number 3
sorted_colors = sorted(color_count.items(), key=lambda x: x[1])
median_color = sorted_colors[len(sorted_colors) // 2][0]

# Number 4
frequencies = list(color_count.values())
mean_freq = sum(frequencies) / len(frequencies)
variance = sum((x - mean_freq) ** 2 for x in frequencies) / len(frequencies)

# Number 5
probability_red = color_count["RED"] / len(all_colors)

# Number 6
def save_to_postgresql():
    import psycopg2

    conn = psycopg2.connect(
        host="localhost",
        database="bincom_test",
        user="postgres",
        password="your_password",
        port="5432"
    )

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS colors (
            id SERIAL PRIMARY KEY,
            color VARCHAR(50) UNIQUE NOT NULL,
            frequency INTEGER NOT NULL
        )
    """)

    for color, frequency in color_count.items():
        cur.execute("""
            INSERT INTO colors (color, frequency)
            VALUES (%s, %s)
            ON CONFLICT (color)
            DO UPDATE SET frequency = EXCLUDED.frequency
        """, (color, frequency))

    conn.commit()
    cur.close()
    conn.close()

# Number 7
def recursive_search(numbers, target, index=0):
    if index == len(numbers):
        return False
    if numbers[index] == target:
        return True
    return recursive_search(numbers, target, index + 1)

# Number 8
binary_number = "".join(random.choice("01") for _ in range(4))
base_10 = int(binary_number, 2)

# Number 9
def fibonacci_sum(n):
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total

print("Colour Frequencies:", dict(color_count))
print("1. Mean colour:", mean_color)
print("2. Most worn colour:", most_worn_color)
print("3. Median colour:", median_color)
print("4. Variance:", variance)
print("5. Probability of red:", probability_red)

# save_to_postgresql()

numbers = [2, 5, 8, 12, 16, 23, 38, 56]
print("7. Search result:", recursive_search(numbers, 23))
print("8. Binary to base 10:", binary_number, "=", base_10)
print("9. Sum of first 50 Fibonacci numbers:", fibonacci_sum(50))
