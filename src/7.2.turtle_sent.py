"""A post office system for sending, reading and searching messages."""


class PostOffice:
    """Allow users to send and receive messages."""

    def __init__(self, usernames):
        self.message_id = 0
        self.boxes = {user: [] for user in usernames}

    def send_message(self, sender, recipient, message_body,
                     urgent=False, subject=""):
        """Send a message and return its unique ID."""
        user_box = self.boxes[recipient]
        self.message_id += 1

        message_details = {
            "id": self.message_id,
            "body": message_body,
            "sender": sender,
            "subject": subject,
            "read": False,
        }

        if urgent:
            user_box.insert(0, message_details)
        else:
            user_box.append(message_details)

        return self.message_id

    def read_inbox(self, username, n=None):
        """Return unread messages and mark them as read."""
        unread = [
            message for message in self.boxes[username]
            if not message["read"]
        ]

        messages = unread[:n]

        for message in messages:
            message["read"] = True

        return messages

    def search_inbox(self, username, text):
        """Return messages containing text in their subject or body."""
        return [
            message for message in self.boxes[username]
            if text in message["subject"]
            or text in message["body"]
        ]


if __name__ == "__main__":
    post = PostOffice(["a", "b"])

    post.send_message("a", "b", "Hello!", subject="Greeting")
    post.send_message("a", "b", "Good morning!")

    print("First read:")
    print(post.read_inbox("b", 1))

    print("Second read:")
    print(post.read_inbox("b"))

    print("Third read:")
    print(post.read_inbox("b"))

    print("Search:")
    print(post.search_inbox("b", "Hello"))