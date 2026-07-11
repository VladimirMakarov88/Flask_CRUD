from sqlalchemy import create_engine, DateTime, Integer, String, func
from sqlalchemy.orm import sessionmaker, DeclarativeBase, MappedColumn, mapped_column
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

DSN = f'postgresql://{os.getenv("db_user")}:{os.getenv("db_password")}@{os.getenv("db_address")}:{os.getenv("db_port")}/{os.getenv("db_name")}'

engine = create_engine(DSN)
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Announcement(Base):

    __tablename__ = 'announcements'
    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)
    title: MappedColumn[str] = mapped_column(String(50), nullable=False)
    description: MappedColumn[str] = mapped_column(String(200))
    created_at: MappedColumn[datetime] = mapped_column(DateTime, default=func.now())
    owner: MappedColumn[str] = mapped_column(String(50))

    def dict(self):
        return {
            'id': self.id,
            'owner': self.owner,
            'title': self.title,
            'description': self.description
        }
    
def create_tables():
    Base.metadata.create_all(engine)

def get_session():
    return Session()