
# Python OOP Chat System

A console-based chatroom simulation developed using Python and Object-Oriented Programming (OOP). The application allows users to create accounts, join chatrooms, exchange messages, and view chat history.

## Features

- **User Management:** Create and manage users.
- **Chatroom Management:** Join and leave chatrooms.
- **Messaging:** Send messages within a chatroom.
- **Message Tracking:** Automatically generate unique message IDs.
- **Chat History:** View previously sent messages.
- **User Listing:** Display users currently in a chatroom.
- **Input Validation:** Prevent empty usernames and messages.
- **Error Handling:** Handle invalid operations.
- **Unit Testing:** Includes automated test cases using Python's unittest framework.

## OOP Concepts Used

| Concept | Implementation |
|---|---|
| Classes and Objects | Message, User and ChatRoom classes |
| Data Organization | Grouping related data and methods within classes |
| Constructors | Initializing objects using `__init__()` |
| Class Variables | Maintaining a shared message counter |
| Instance Variables | Storing user and chatroom information |
| Special Methods | Custom message representation using `__str__()` |

## Project Structure

```text
python-oop-chat-system/
│
├── chat_system.py
├── test_chat_system.py
└── README.md
```

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- unittest (Python Standard Library)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Akanks-collab/python-oop-chat-system.git
```

### 2. Navigate to the Project Directory

```bash
cd python-oop-chat-system
```

### 3. Run the Application

```bash
python chat_system.py
```

### 4. Run Unit Tests

```bash
python -m unittest -v test_chat_system.py
```

## Unit Testing

Automated test cases are included to check the following functionalities:

- User creation and validation
- Chatroom joining and leaving
- Duplicate membership prevention
- Message creation and ID generation
- Empty message validation
- Unauthorized message sending
- Chat history
- Chatroom user listing
- Invalid chatroom operations

*Test results should be verified by running the test suite.*

## Future Improvements

- Support for multiple chatrooms.
- Persistent message storage.
- Real-time communication using Python sockets.
- Graphical user interface (GUI).

## Author

**Akanksha Singh**

- GitHub: [Akanks-collab](https://github.com/Akanks-collab)
- Repository: [Python OOP Chat System](https://github.com/Akanks-collab/python-oop-chat-system)
