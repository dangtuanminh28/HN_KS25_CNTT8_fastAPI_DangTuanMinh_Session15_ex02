from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
DATABASE_URL = "mysql+pymysql://root:cellfite90@localhost:3306/fast_api_ex02"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base = declarative_base()
def get_db() :
    db = SessionLocal()
    try:
        yield db
    finally :
        db.close()