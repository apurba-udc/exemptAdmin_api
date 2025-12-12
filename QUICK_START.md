# Quick Start Guide

## 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## 2. Start the Server

```bash
# Method 1: Using the startup script
python start_server.py

# Method 2: Direct uvicorn
uvicorn main:app --host 0.0.0.0 --port 2000 --reload

# Method 3: Using main.py
python main.py
```

## 3. Verify Installation

Open your browser and go to:
- API Docs: http://localhost:2000/docs
- Health Check: http://localhost:2000/health

## 4. Quick Test

### Step 1: Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

Copy the `access_token` from the response.

### Step 2: Create Entry
```bash
curl -X POST "http://localhost:8000/exempt-list/" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "TEST123",
    "OWNER_NAME": "Test Owner",
    "OWNER_GROUP": "Government"
  }'
```

### Step 3: Get All Entries
```bash
curl -X GET "http://localhost:8000/exempt-list/" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 5. User Accounts

| Username | Password | Role  | Access |
|----------|----------|-------|--------|
| admin    | admin123 | admin | Full CRUD |
| user     | user123  | user  | Read only |

## 6. Available Endpoints

- `POST /auth/login` - Get JWT token
- `POST /exempt-list/` - Create entry (admin)
- `GET /exempt-list/` - Get all entries
- `GET /exempt-list/reg/{reg_number}` - Get by registration
- `GET /exempt-list/group/{owner_group}` - Get by group
- `PUT /exempt-list/{reg_number}` - Update entry (admin)
- `DELETE /exempt-list/{reg_number}` - Delete entry (admin)

## 7. Complete curl Examples

See `curl_commands.md` for comprehensive testing commands.
