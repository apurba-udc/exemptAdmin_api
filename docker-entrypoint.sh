#!/bin/bash

# Docker entrypoint script for Exempt List API
set -e

# Function to wait for database connection
wait_for_database() {
    echo "Waiting for database connection..."
    python3 -c "
import time
import urllib.parse
from sqlalchemy import create_engine, text
import sys

# Database configuration from environment variables
DATABASE_CONFIG = {
    'SERVER': '$DB_SERVER',
    'DATABASE': '$DB_NAME',
    'USERNAME': '$DB_USER',
    'PASSWORD': '$DB_PASSWORD',
    'DRIVER': '$DB_DRIVER'
}

# Create connection string
params = urllib.parse.quote_plus(
    f\"DRIVER={{{DATABASE_CONFIG['DRIVER']}}};\"\
    f\"SERVER={DATABASE_CONFIG['SERVER']};\"\
    f\"DATABASE={DATABASE_CONFIG['DATABASE']};\"\
    f\"UID={DATABASE_CONFIG['USERNAME']};\"\
    f\"PWD={DATABASE_CONFIG['PASSWORD']};\"\
    f\"TrustServerCertificate=yes;\"
)

DATABASE_URL = f'mssql+pyodbc:///?odbc_connect={params}'

max_retries = 30
retry_count = 0

while retry_count < max_retries:
    try:
        engine = create_engine(DATABASE_URL)
        with engine.connect() as conn:
            conn.execute(text('SELECT 1'))
            print('Database connection successful!')
            sys.exit(0)
    except Exception as e:
        retry_count += 1
        print(f'Database connection attempt {retry_count}/{max_retries} failed: {e}')
        if retry_count >= max_retries:
            print('Failed to connect to database after maximum retries')
            sys.exit(1)
        time.sleep(2)
"
}

# Function to create necessary directories
setup_directories() {
    echo "Setting up directories..."
    mkdir -p /app/logs
}

# Function to print startup information
print_startup_info() {
    echo "=================================="
    echo "Exempt List Management API"
    echo "=================================="
    echo "Database Server: $DB_SERVER"
    echo "Database Name: $DB_NAME"
    echo "API Host: $API_HOST"
    echo "API Port: $API_PORT"
    echo "=================================="
}

# Main execution
main() {
    print_startup_info
    setup_directories
    wait_for_database
    
    echo "Starting Exempt List API..."
    exec "$@"
}

# Run main function with all arguments
main "$@"
