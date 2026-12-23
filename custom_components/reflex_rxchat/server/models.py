from pydantic import BaseModel

from .events import ServerMessage


class Conversation(BaseModel):
    id: str
    title: str
    usernames: list[str] = []
    messages: list[ServerMessage] = []

    def add_message(self, message: ServerMessage):
        username: str | None = getattr(message, "username", None)
        if username is not None and username not in self.usernames:
            self.usernames.append(username)
        self.messages.append(message)

    def remove_user(self, username: str):
        self.usernames.remove(username)

    def user_count(self) -> int:
        return len([username for username in self.usernames if username != "_system"])

    def tail(self, num_messages: int) -> "Conversation":
        return Conversation(
            id=self.id,
            title=self.title,
            usernames=self.usernames,
            messages=self.messages[:num_messages],
        )
