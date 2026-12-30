from dotenv import load_dotenv
import os 
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

SessaoBanco = sessionmaker(
    bind=engine,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass