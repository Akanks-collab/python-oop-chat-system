
# ==========================================
# PYTHON OOP CHAT SYSTEM
# ==========================================


# -------------------------------
# Message Class
# -------------------------------

class Message:

    message_counter = 1

    def __init__(self, sender, content):
        self.sender = sender
        self.content = content
        self.id = Message.message_counter

        Message.message_counter += 1

    def __str__(self):
        return f"({self.id}) {self.sender.username}: {self.content}"


# -------------------------------
# User Class
# -------------------------------

class User:

    def __init__(self, username):

        if not username.strip():
            raise ValueError("Username cannot be empty.")

        self.username = username
        self.chatroom = None

    def join_chatroom(self, chatroom):

        if self.chatroom is not None:
            print(f"{self.username} is already in a chatroom.")
            return

        chatroom.add_user(self)
        self.chatroom = chatroom

        print(f"{self.username} joined {chatroom.name}")

    def leave_chatroom(self):

        if self.chatroom is None:
            print(f"{self.username} is not in any chatroom.")
            return

        room = self.chatroom

        room.remove_user(self)
        self.chatroom = None

        print(f"{self.username} left {room.name}")

    def send_message(self, content):

        if self.chatroom is None:
            print(
                f"{self.username} cannot send a message "
                "(not in a chatroom)."
            )
            return

        self.chatroom.broadcast(self, content)


# -------------------------------
# ChatRoom Class
# -------------------------------

class ChatRoom:

    def __init__(self, name):

        if not name.strip():
            raise ValueError("Chatroom name cannot be empty.")

        self.name = name
        self.users = []
        self.messages = []

    def add_user(self, user):

        if user in self.users:
            print(f"{user.username} is already in this chatroom.")
            return

        self.users.append(user)

    def remove_user(self, user):

        if user in self.users:
            self.users.remove(user)
        else:
            print(f"{user.username} is not in this chatroom.")

    def broadcast(self, sender, content):

        if sender not in self.users:
            print("You must join the chatroom first.")
            return

        if not content.strip():
            print("Message cannot be empty.")
            return

        message = Message(sender, content)

        self.messages.append(message)

        print(f"\nNew message in {self.name}:")
        print(message)

    def show_chat_history(self):

        print(f"\nChat History of {self.name}:")

        if not self.messages:
            print("No messages yet.")
            return

        for msg in self.messages:
            print(msg)

    def show_users(self):

        print(f"\nUsers in {self.name}:")

        if not self.users:
            print("No users in this chatroom.")
            return

        for user in self.users:
            print(user.username)


# ==========================================
# MENU DRIVEN APPLICATION
# ==========================================

def main():

    room = ChatRoom("Python Lounge")

    users = {}

    while True:

        print("\n===== PYTHON CHAT SYSTEM =====")

        print("1. Create User")
        print("2. Join Chatroom")
        print("3. Leave Chatroom")
        print("4. Send Message")
        print("5. Show Chat History")
        print("6. Show Chatroom Users")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                username = input("Enter username: ").strip()

                if username in users:
                    print("Username already exists.")
                else:
                    users[username] = User(username)
                    print("User created successfully!")

            elif choice == "2":

                username = input("Enter username: ").strip()

                if username in users:
                    users[username].join_chatroom(room)
                else:
                    print("User does not exist.")

            elif choice == "3":

                username = input("Enter username: ").strip()

                if username in users:
                    users[username].leave_chatroom()
                else:
                    print("User does not exist.")

            elif choice == "4":

                username = input("Enter username: ").strip()

                if username in users:

                    content = input("Enter message: ")
                    users[username].send_message(content)

                else:
                    print("User does not exist.")

            elif choice == "5":

                room.show_chat_history()

            elif choice == "6":

                room.show_users()

            elif choice == "7":

                print("Thank you for using Python Chat System!")
                break

            else:

                print("Invalid choice. Try again.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
