from datetime import datetime, timedelta, timezone
from uuid import UUID, uuid4

from jose import JWTError, jwt
from passlib.context import CryptContext

from .config import settings
from .models import User, UserCreate

_pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def _hash_password(password: str) -> str:
    return _pwd_context.hash(password)


def _verify_password(plain: str, hashed: str) -> bool:
    return _pwd_context.verify(plain, hashed)


def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expire_minutes)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        return payload.get("sub")
    except JWTError:
        return None


class UserStore:
    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    async def register(self, data: UserCreate) -> User:
        if data.email in self._users:
            raise ValueError("Email already registered")
        user = User(
            id=uuid4(),
            email=data.email,
            hashed_password=_hash_password(data.password),
        )
        self._users[data.email] = user
        return user

    async def authenticate(self, email: str, password: str) -> User | None:
        user = self._users.get(email)
        if not user or not _verify_password(password, user.hashed_password):
            return None
        return user

    async def get_by_email(self, email: str) -> User | None:
        return self._users.get(email)
