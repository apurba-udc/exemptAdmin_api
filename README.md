# Exempt List Management API

A FastAPI-based REST API for managing exempt vehicle registrations with Microsoft SQL Server backend.

## Features

- **CRUD Operations**: Create, Read, Update, Delete exempt vehicle entries
- **Authentication**: JWT-based authentication with role-based access control
- **Security**: Admin-only operations for sensitive data modifications
- **Image Support**: Base64 encoded image storage and retrieval
- **Multiple Query Options**: Search by registration number, owner group, or get all entries
- **Database Integration**: Microsoft SQL Server with SQLAlchemy ORM

## Quick Start

### Option 1: Docker Deployment (Recommended)

```bash
# Clone and navigate to project
git clone <repository>
cd exemptAdmin

# Configure environment
cp environment.template .env
# Edit .env with your database credentials

# Start with Docker Compose
docker-compose up -d

# API will be available at http://localhost:2000
```

**📖 [Complete Docker Guide](DOCKER_DEPLOYMENT.md)**

### Option 2: Local Python Installation

#### Prerequisites
- Python 3.8+
- Microsoft SQL Server with ODBC Driver 18
- Access to the ZAKTOLL database

#### Installation

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure Environment**
Create a `.env` file (optional - default values are configured):
```env
SECRET_KEY=your-super-secret-key-change-this-in-production
DB_SERVER=115.127.158.186
DB_NAME=ZAKTOLL
DB_USER=exemptadmin
DB_PASSWORD=KFZ=123P
```

3. **Run the Application**
```bash
python main.py
```

The API will be available at `http://localhost:2000`

### API Documentation

- **Interactive API Docs**: `http://localhost:2000/docs`
- **Alternative Docs**: `http://localhost:2000/redoc`

## Authentication

The API uses JWT (JSON Web Tokens) for authentication with two predefined users:

| Username | Password | Role  | Permissions |
|----------|----------|-------|-------------|
| admin    | admin123 | admin | Full CRUD access |
| user     | user123  | user  | Read-only access |

### Getting a Token

```bash
curl -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

## API Endpoints

### Authentication
- `POST /auth/login` - Login and get JWT token

### CRUD Operations
- `POST /exempt-list/` - Create new entry (Admin only)
- `GET /exempt-list/` - Get all entries
- `GET /exempt-list/reg/{reg_number}` - Get entry by registration number
- `GET /exempt-list/group/{owner_group}` - Get entries by owner group
- `GET /exempt-list/suspended/{is_suspended}` - Get entries by suspended status
- `PUT /exempt-list/{reg_number}` - Update entry (Admin only)
- `DELETE /exempt-list/{reg_number}` - Delete entry (Admin only)

### Utility
- `GET /health` - Health check
- `GET /` - API information

## Database Schema

The API works with the `EXEMT_LIST` table:

```sql
CREATE TABLE [dbo].[EXEMT_LIST](
    [ID] [int] IDENTITY(1,1) NOT NULL,
    [REG_NUMBER] [nvarchar](30) NOT NULL,
    [OWNER_NAME] [nvarchar](30) NULL,
    [OWNER_GROUP] [nvarchar](30) NULL,
    [REFERENCE] [nvarchar](30) NULL,
    [CONTACT_NUMBER] [nvarchar](30) NULL,
    [APPROVED_BY] [nvarchar](30) NULL,
    [COMMENTS] [nvarchar](30) NULL,
    [PIC] [image] NULL,
    [SUSPENDED] [bit] NULL,
    [DATE_CREATED] [datetime] NULL
)
```

## Security Features

1. **JWT Authentication**: All endpoints except login require valid JWT tokens
2. **Role-based Access**: Admin role required for create, update, delete operations
3. **Input Validation**: Pydantic models ensure data integrity
4. **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection attacks
5. **CORS Configuration**: Configurable Cross-Origin Resource Sharing

## Image Handling

Images are stored as binary data in the database and handled as Base64 encoded strings in the API:

- **Upload**: Send Base64 encoded image in the `PIC` field
- **Retrieve**: Images are returned as Base64 encoded strings
- **Update**: Send new Base64 string to update image, empty string to remove

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- `200` - Success
- `201` - Created
- `204` - No Content (successful deletion)
- `400` - Bad Request (validation errors)
- `401` - Unauthorized (invalid/missing token)
- `403` - Forbidden (insufficient permissions)
- `404` - Not Found
- `422` - Unprocessable Entity (validation errors)

## Testing

Use the provided curl commands in `curl_commands.md` for comprehensive API testing.

### Example Test Flow

1. Login to get token
2. Create sample entries
3. Query entries (all, by reg number, by group)
4. Update entries
5. Delete entries
6. Test error scenarios

## Production Deployment

### Security Considerations

1. **Change Default Passwords**: Update the hardcoded user credentials
2. **Environment Variables**: Use environment variables for sensitive data
3. **Secret Key**: Generate a strong, random SECRET_KEY
4. **CORS**: Configure CORS origins appropriately
5. **HTTPS**: Deploy with SSL/TLS encryption
6. **Database Security**: Use proper database security measures

### Deployment Options

#### Docker (Recommended)
```bash
# Using Docker Compose
docker-compose up -d

# Using Docker directly  
docker build -t exempt-list-api .
docker run -d -p 2000:2000 --env-file .env exempt-list-api
```

#### Traditional Deployment
1. **Cloud Services**: Deploy to AWS, Azure, or GCP
2. **Reverse Proxy**: Use nginx or similar for production
3. **Process Manager**: Use gunicorn or similar WSGI server

```bash
# Production WSGI server
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:2000
```

#### Container Features
- 🐳 **Multi-stage Docker build** with MSSQL ODBC drivers
- 🔒 **Security hardened** with non-root user
- 🏥 **Health checks** and monitoring
- 📊 **Resource limits** and logging
- 🔄 **Auto-restart** policies

## File Structure

```
├── main.py                 # FastAPI application and endpoints
├── database.py             # Database connection and models  
├── schemas.py              # Pydantic schemas for request/response
├── auth.py                 # Authentication and security
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── curl_commands.md        # API testing commands
├── README.md              # Main documentation
├── Dockerfile             # Container definition
├── docker-compose.yml     # Docker Compose configuration
├── docker-entrypoint.sh   # Container startup script
├── .dockerignore          # Docker build exclusions
├── environment.template   # Environment variables template
├── DOCKER_DEPLOYMENT.md   # Docker deployment guide
├── QUICK_START.md         # Quick installation guide
└── start_server.py        # Local development server
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Submit a pull request

## License

This project is proprietary software for exempt vehicle management.
