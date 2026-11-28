"""Find the secret messages hidden in a binary file."""

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def parsle_tongue(file_path):
    """Return the hidden messages: 5+ lowercase letters ending with !"""
    messages = []
    message = ""

    with open(file_path, "rb") as file:
        byte = file.read(1)

        while byte:
            char = byte.decode("latin-1")

            if char in LETTERS:
                message += char
            elif char == "!" and len(message) >= 5:
                messages.append(message + "!")
                message = ""
            else:
                message = ""

            byte = file.read(1)

    return messages


if __name__ == "__main__":
    print(parsle_tongue("resources/logo.jpg"))