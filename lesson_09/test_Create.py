from typing import Optional
import pytest
from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

DATABASE_URL = "postgresql://postgres:password@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

class Teacher(Base):
    __tablename__ = "teacher"

    teacher_id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]
    group_id: Mapped[Optional[int]]

@pytest.fixture
def db_session():
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection)

    yield session

    session.close()
    transaction.rollback()
    connection.close()

# Вспомогательная функция для получения свободного ID
def get_next_id(session: Session) -> int:
    max_id = session.scalar(select(func.max(Teacher.teacher_id)))
    return (max_id or 0) + 1

def test_create_teacher(db_session: Session):
    next_id = get_next_id(db_session)
    new_teacher = Teacher(teacher_id=next_id, email="ivanov@example.com", group_id=None)
    db_session.add(new_teacher)
    db_session.flush()

    stmt = select(Teacher).where(Teacher.teacher_id == next_id)
    saved_teacher = db_session.scalar(stmt)

    assert saved_teacher is not None
    assert saved_teacher.email == "ivanov@example.com"
    assert saved_teacher.group_id is None