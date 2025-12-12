from sqlalchemy import create_engine, Column, Integer, String, LargeBinary, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import urllib.parse

# Database configuration
DATABASE_CONFIG = {
    'SERVER': '115.127.158.186',
    'DATABASE': 'ZAKTOLL',
    'USERNAME': 'exemptadmin',
    'PASSWORD': 'KFZ=123P',
    'DRIVER': 'ODBC Driver 18 for SQL Server'
}

# Create connection string
params = urllib.parse.quote_plus(
    f"DRIVER={{{DATABASE_CONFIG['DRIVER']}}};"
    f"SERVER={DATABASE_CONFIG['SERVER']};"
    f"DATABASE={DATABASE_CONFIG['DATABASE']};"
    f"UID={DATABASE_CONFIG['USERNAME']};"
    f"PWD={DATABASE_CONFIG['PASSWORD']};"
    f"TrustServerCertificate=yes;"
)

DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

# Create engine
engine = create_engine(DATABASE_URL, echo=True)

# Create session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class
Base = declarative_base()

# Database model for EXEMT_LIST table
class ExemptList(Base):
    __tablename__ = "EXEMT_LIST"
    
    ID = Column(Integer, primary_key=True, index=True, autoincrement=True)
    REG_NUMBER = Column(String(30), nullable=False, unique=True, index=True)
    OWNER_NAME = Column(String(30), nullable=True)
    OWNER_GROUP = Column(String(30), nullable=True)
    REFERENCE = Column(String(30), nullable=True)
    CONTACT_NUMBER = Column(String(30), nullable=True)
    APPROVED_BY = Column(String(30), nullable=True)
    COMMENTS = Column(String(30), nullable=True)
    PIC = Column(LargeBinary, nullable=True)
    SUSPENDED = Column(Boolean, nullable=True)
    DATE_CREATED = Column(DateTime, nullable=True)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
