import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Security Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-key-change-this-in-production")

# Database Configuration
DATABASE_CONFIG = {
    'SERVER': os.getenv('DB_SERVER', '115.127.158.186'),
    'DATABASE': os.getenv('DB_NAME', 'ZAKTOLL'),
    'USERNAME': os.getenv('DB_USER', 'exemptadmin'),
    'PASSWORD': os.getenv('DB_PASSWORD', 'KFZ=123P'),
    'DRIVER': os.getenv('DB_DRIVER', 'ODBC Driver 18 for SQL Server')
}

# JWT Configuration
ACCESS_TOKEN_EXPIRE_MINUTES = 30
ALGORITHM = "HS256"

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 2000
