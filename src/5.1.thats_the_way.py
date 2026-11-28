"""Find files whose names start with deep."""

import os


def thats_the_way(directory):
    """Return files starting with deep."""
    return [
        filename
        for filename in os.listdir(directory)
        if filename.startswith("deep")
        and os.path.isfile(os.path.join(directory, filename))
    ]


if __name__ == "__main__":
    path = input("Enter directory path: ")
    print(thats_the_way(path))