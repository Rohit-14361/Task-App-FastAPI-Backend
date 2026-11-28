from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from src.utils.settings import settings

Base=declarative_base()

engine=create_engine(url=settings.DB_CONNECTION)


LocalSession=sessionmaker(bind=engine)


# create a  session for db for when i want it is working as directive when i want i can use some query

def get_db():
    session=LocalSession()
    try:
        yield session
    finally:
        session.close()