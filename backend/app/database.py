from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql://postgres:1234@localhost:5432/aqyl_project_db"

engine  = create_engine(DATABASE_URL)


Session = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass
def get_db():
    db = Session()
    try:
        yield db
    except Exception:
        raise

    finally:
        db.close()

