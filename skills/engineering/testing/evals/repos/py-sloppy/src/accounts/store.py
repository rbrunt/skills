from dataclasses import dataclass, field


@dataclass
class User:
    email: str


@dataclass
class UserStore:
    users: dict[str, User] = field(default_factory=dict)

    def add(self, user: User) -> None:
        self.users[user.email] = user

    def exists(self, email: str) -> bool:
        return email in self.users
