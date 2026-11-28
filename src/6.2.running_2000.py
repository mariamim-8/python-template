def count_words(text):
    """Return a dictionary: each word in the text and its length."""
    clean_text = "".join(
        char for char in text if char.isalpha() or char in " \n"
    )
    words = clean_text.lower().split()
    return {word: len(word) for word in words}


if __name__ == "__main__":
    assert count_words(text) == expected_result
    print("All good!")