"""Mix the items of several iterables together."""


def interleave(*iterables):
    """Return a list with the items of the iterables, one from each in turn."""
    result = []

    for items in zip(*iterables):
        for item in items:
            result.append(item)

    return result


def interleave_generator(*iterables):
    """Yield the items of the iterables, one from each in turn."""
    for items in zip(*iterables):
        for item in items:
            yield item


if __name__ == "__main__":
    print(interleave("abc", [1, 2, 3], ("!", "@", "#")))
    print(list(interleave_generator("abc", [1, 2, 3], ("!", "@", "#"))))