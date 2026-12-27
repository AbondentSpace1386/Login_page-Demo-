from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

DATABASE_URL= "sqlite:///./app.db"

# crating the engin to manage connection

engin=create_engine(DATABASE_URL,connect_args={"check_same_thread":False})

# To create sessions
localSession=sessionmaker(engin,autoflush=False)


# Base class all table models will inherit
class Base(DeclarativeBase):
    pass

def get_db():
    ''' gives each request its own session the close it'''

    db=localSession()
    try:
        yield db
    finally:
        db.close