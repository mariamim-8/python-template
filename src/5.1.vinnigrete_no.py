"""Generate a random date between two given dates."""

import random
from datetime import date, timedelta


def vinnigrete_no(start_date, end_date):
    """Print a random date and a special message on Mondays."""
    start, end = sorted([
        date.fromisoformat(start_date),
        date.fromisoformat(end_date)
    ])

    days = (end - start).days
    random_date = start + timedelta(days=random.randint(0, days))

    print(random_date)

    if random_date.weekday() == 0:
        print("אין לי ויניגרט!")


if __name__ == "__main__":
    first_date = input("Enter first date (YYYY-MM-DD): ")
    second_date = input("Enter second date (YYYY-MM-DD): ")

    vinnigrete_no(first_date, second_date)