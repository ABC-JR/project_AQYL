from sqlalchemy import Column , Integer,String,TIMESTAMP ,text

from .database import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True , nullable= False)
    email = Column(String, unique=True)
    password = Column(String)
    created_at = Column(
        TIMESTAMP(timezone=True),
        server_default=text('clock_timestamp()'),
        nullable=False
    )

