
import unittest
from unittest.mock import patch
from io import StringIO

from chat_system import Message, User, ChatRoom


class TestChatSystem(unittest.TestCase):

    def setUp(self):
        """
        Runs before every test case.
        Creates fresh users and chatroom.
        """

        Message.message_counter = 1

        self.room = ChatRoom("Python Lounge")

        self.alice = User("Alice")
        self.bob = User("Bob")


    # -------------------------------
    # USER TESTS
    # -------------------------------

    def test_user_creation(self):

        self.assertEqual(self.alice.username, "Alice")
        self.assertIsNone(self.alice.chatroom)


    def test_empty_username(self):

        with self.assertRaises(ValueError):
            User("")


    def test_join_chatroom(self):

        self.alice.join_chatroom(self.room)

        self.assertIn(self.alice, self.room.users)
        self.assertEqual(self.alice.chatroom, self.room)


    def test_duplicate_join(self):

        self.alice.join_chatroom(self.room)
        self.alice.join_chatroom(self.room)

        self.assertEqual(self.room.users.count(self.alice), 1)


    def test_leave_chatroom(self):

        self.alice.join_chatroom(self.room)
        self.alice.leave_chatroom()

        self.assertNotIn(self.alice, self.room.users)
        self.assertIsNone(self.alice.chatroom)


    # -------------------------------
    # MESSAGE TESTS
    # -------------------------------

    def test_send_message(self):

        self.alice.join_chatroom(self.room)

        self.alice.send_message("Hello Bob!")

        self.assertEqual(len(self.room.messages), 1)

        self.assertEqual(
            self.room.messages[0].content,
            "Hello Bob!"
        )


    def test_message_id(self):

        self.alice.join_chatroom(self.room)

        self.alice.send_message("First message")
        self.alice.send_message("Second message")

        self.assertEqual(self.room.messages[0].id, 1)
        self.assertEqual(self.room.messages[1].id, 2)


    def test_empty_message(self):

        self.alice.join_chatroom(self.room)

        self.alice.send_message("   ")

        self.assertEqual(len(self.room.messages), 0)


    def test_non_member_cannot_send(self):

        self.alice.send_message("Hello!")

        self.assertEqual(len(self.room.messages), 0)


    # -------------------------------
    # CHATROOM TESTS
    # -------------------------------

    def test_remove_non_member(self):

        with patch("builtins.print") as mock_print:
            self.room.remove_user(self.alice)

        mock_print.assert_called_once()


    def test_chat_history(self):

        self.alice.join_chatroom(self.room)
        self.alice.send_message("Hello!")

        with patch("sys.stdout", new_callable=StringIO) as output:
            self.room.show_chat_history()

        self.assertIn("Hello!", output.getvalue())


    def test_show_users(self):

        self.alice.join_chatroom(self.room)

        with patch("sys.stdout", new_callable=StringIO) as output:
            self.room.show_users()

        self.assertIn("Alice", output.getvalue())


    def test_empty_chatroom_name(self):

        with self.assertRaises(ValueError):
            ChatRoom("")


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":
    unittest.main()
