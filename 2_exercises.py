"""Five conditional and loop exercises on a small sample of drink sales.
The sales numbers are made-up practice data, not Coca-Cola data."""

SALES = {"Mon": 120, "Tue": 95, "Wed": 140, "Thu": 80, "Fri": 210, "Sat": 260, "Sun": 190}

def sugar_level(grams_per_100ml):
    """1. if / elif / else: put a drink in a sugar band."""
    if grams_per_100ml <= 0.5:
        return "sugar-free"
    elif grams_per_100ml <= 5:
        return "low"
    return "high"

def total_sales(sales):
    """2. for loop: add up the week without using sum()."""
    total = 0
    for bottles in sales.values():
        total += bottles
    return total

def best_day(sales):
    """3. loop + if: find the best day without using max()."""
    best = None
    for day in sales:
        if best is None or sales[day] > sales[best]:
            best = day
    return best

def days_above_average(sales):
    """4. loop + condition: list the days above the average."""
    average = total_sales(sales) / len(sales)
    days = []
    for day, bottles in sales.items():
        if bottles > average:
            days.append(day)
    return days

def days_until_reorder(stock, daily_sales, reorder_level):
    """5. while loop: count days until stock reaches the reorder level."""
    days = 0
    while stock > reorder_level:
        stock -= daily_sales
        days += 1
    return days

if __name__ == "__main__":
    print("1. Sugar level of 10.6 g/100 ml :", sugar_level(10.6))
    print("2. Total bottles in the week    :", total_sales(SALES))
    print("3. Best day                     :", best_day(SALES))
    print("4. Days above average           :", days_above_average(SALES))
    print("5. Days until reorder           :", days_until_reorder(1000, 150, 200))
