from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Titles(Base):
    __tablename__ = 'titles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    type = Column(String, primary_key=False )
    genres = Column(String, primary_key=False )
    rating = Column(Float, primary_key=False )
    poster_url = Column(String, primary_key=False )


class Episodes(Base):
    __tablename__ = 'episodes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title_id = Column(Integer, primary_key=False )
    season_number = Column(Integer, primary_key=False )
    episode_number = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    video_url = Column(String, primary_key=False )


class WatchProgress(Base):
    __tablename__ = 'watch_progress'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    episode_id = Column(Integer, primary_key=False )
    progress_seconds = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Favorites(Base):
    __tablename__ = 'favorites'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    title_id = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


