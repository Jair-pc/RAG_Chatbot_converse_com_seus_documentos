from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Session

from connect_database import engine


class Base(DeclarativeBase):
    pass


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(36), nullable=False, index=True)
    role = Column(String(10), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


Base.metadata.create_all(engine)


class ConversationMemory:
    def save(self, session_id: str, role: str, content: str):
        with Session(engine) as session:
            msg = Conversation(session_id=session_id, role=role, content=content)
            session.add(msg)
            session.commit()

    def get_history(self, session_id: str, limit: int = 10) -> list[dict]:
        with Session(engine) as session:
            msgs = (
                session.query(Conversation)
                .filter(Conversation.session_id == session_id)
                .order_by(Conversation.created_at.asc())
                .limit(limit)
                .all()
            )
            return [{"role": m.role, "content": m.content} for m in msgs]
