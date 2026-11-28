"""Calculate the total price of a recipe."""


def get_recipe_price(prices, optionals=None, **quantities):
    """Return the total cost of the required ingredients."""
    if optionals is None:
        optionals = []

    total = 0

    for ingredient in prices:
        if ingredient not in optionals:
            price = prices[ingredient]
            grams = quantities[ingredient]
            total += price * grams / 100

    return total


if __name__ == "__main__":
    print(get_recipe_price(
        {"chocolate": 18, "milk": 8},
        chocolate=200, milk=100
    ))

    print(get_recipe_price(
        {"chocolate": 18, "milk": 8},
        optionals=["milk"], chocolate=300
    ))

    print(get_recipe_price({}))