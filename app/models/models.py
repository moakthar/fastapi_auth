from sqlalchemy import Column, Integer, String
from ..database.connections import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100), unique=True)

    email = Column(String(100), unique=True)

    password = Column(String(255))

    reset_token = Column(String(255), nullable=True)

    token = Column(String(500), unique=True)


class BlacklistedToken(Base):

    __tablename__ = "blacklisted_tokens"

    id = Column(Integer, primary_key=True, index=True)

    token = Column(String(500), unique=True)