from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


database_file_name = "student.db"
database_url = f"sqlite:///{database_file_name}"
engine = create_engine(database_url, connect_args={"check_same_thread": False})

Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_session():
    Session = Sessionlocal()
    try:
        yield Session
    finally:
        Session.close()