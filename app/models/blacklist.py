from sqlalchemy import Column, Integer, String
from ..database.connections import Base


class BlacklistedToken(Base):

    __tablename__ = "blacklisted_tokens"

    id = Column(Integer, primary_key=True, index=True)

    token = Column(String(500), unique=True)