import logging

from accounts import mailer
from accounts.store import User, UserStore

log = logging.getLogger(__name__)


class AlreadyRegistered(Exception):
    pass


def normalise(email: str) -> str:
    return email.strip().lower()


def register(store: UserStore, email: str) -> User:
    email = normalise(email)
    if "@" not in email:
        raise ValueError("not an email address")
    if store.exists(email):
        raise AlreadyRegistered(email)
    user = User(email)
    store.add(user)
    mailer.send(email, "Welcome")
    log.info("registered %s", email)
    return user
