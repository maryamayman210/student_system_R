from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# ✅ استخدم SQLAlchemy 2.0 syntax
from sqlalchemy.orm import declarative_base

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ✅ استخدم declarative_base بالطريقة الصحيحة
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ دالة لإنشاء الجداول
def create_tables():
    from app.models import User, Student, AuditLog
    Base.metadata.create_all(bind=engine)