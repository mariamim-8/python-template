"""Create a dictionary of word lengths."""


def long_cat_is_long(text):
    """Return a dictionary containing words and their lengths."""
    clean_text = "".join(
        char for char in text.lower()
        if char.isalpha() or char.isspace()
    )

    return {word: len(word) for word in clean_text.split()}


if __name__ == "__main__":
    text = """
    You see, wire telegraph is a kind of a very, very long cat.
    You pull his tail in New York and his head is meowing in Los Angeles.
    Do you understand this?
    And radio operates exactly the same way: you send signals here,
    they receive them there.
    The only difference is that there is no cat.
    """

    print(long_cat_is_long(text))