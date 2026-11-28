"""Interleave elements from multiple iterables."""


def generator_interleaves(*iterables):
    """Yield elements from iterables in alternating order."""
    iterators = [iter(item) for item in iterables]

    while iterators:
        active_iterators = []

        for iterator in iterators:
            try:
                yield next(iterator)
                active_iterators.append(iterator)
            except StopIteration:
                continue

        iterators = active_iterators


def interleaves(*iterables):
    """Return a list of interleaved elements."""
    return list(generator_interleaves(*iterables))


if __name__ == "__main__":
    print(interleaves("abc", [1, 2, 3], ("!", "@", "#")))

    print(list(generator_interleaves(
        "abc", [1, 2, 3], ("!", "@", "#")
    )))