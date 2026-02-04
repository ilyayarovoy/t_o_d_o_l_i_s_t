
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, sessionmaker
from sqlalchemy import create_engine, Integer, String, Boolean


engine = create_engine("sqlite:///todo.db", echo=False)

class Base(DeclarativeBase):
    pass


SessionLocal = sessionmaker(bind=engine)

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    is_done: Mapped[bool] = mapped_column(Boolean, default=False)


Base.metadata.create_all(engine)