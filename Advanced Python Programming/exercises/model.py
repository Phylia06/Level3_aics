from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Create a new declarative base
Base = declarative_base()

# Define a model class
class Userlyr(Base):
    __tablename__ = 'userlyr'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
# Create an engine and a session
engine = create_engine('sqlite:///lyricss.db')
Session = sessionmaker(bind=engine)
session = Session()

# Create all tables in the database
Base.metadata.create_all(engine)