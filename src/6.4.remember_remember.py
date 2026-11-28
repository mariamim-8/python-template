from PIL import Image


def remember_remember(file_path):
    image = Image.open(file_path)
    width, height = image.size
    message = ""

    for x in range(width):
        for y in range(height):
            if image.getpixel((x, y)) == 1:
                message += chr(y)

    return message


if __name__ == "__main__":
    print(remember_remember("resources/code.png"))