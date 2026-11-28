"""Group elements according to a given function."""


def group_by(function, iterable):
    """Return a dictionary of grouped elements."""
    result = {}

    for item in iterable:
        key = function(item)

        if key not in result:
            result[key] = []

        result[key].append(item)

    return result


if __name__ == "__main__":
    print(group_by(len, ["hi", "bye", "yo", "try"]))