# API Curl Commands

Base URL: `http://localhost:2000`

## Authentication

### 1. Login as Admin
```bash
curl -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### 2. Login as User
```bash
curl -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user",
    "password": "user123"
  }'
```

**Note:** Copy the `access_token` from the response and use it in the Authorization header for protected endpoints.

## CRUD Operations

### 3. Create New Exempt Entry (Admin Only)
```bash
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "ABC123",
    "OWNER_NAME": "John Doe",
    "OWNER_GROUP": "Government",
    "REFERENCE": "REF001",
    "CONTACT_NUMBER": "01712345678",
    "APPROVED_BY": "Admin User",
    "COMMENTS": "Official vehicle",
    "SUSPENDED": false,
    "DATE_CREATED": "2025-12-12T13:30:00"
  }'
```

### 4. Create Entry with Image (Admin Only)
```bash
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "XYZ789",
    "OWNER_NAME": "Jane Smith",
    "OWNER_GROUP": "Emergency",
    "REFERENCE": "REF002",
    "CONTACT_NUMBER": "01798765432",
    "APPROVED_BY": "Admin User",
    "COMMENTS": "Ambulance",
    "PIC": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg=="
  }'
```

### 5. Get All Exempt Entries
```bash
curl -X GET "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 6. Get Entry by Registration Number
```bash
curl -X GET "http://localhost:2000/exempt-list/reg/ABC123" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 7. Get Entries by Owner Group
```bash
curl -X GET "http://localhost:2000/exempt-list/group/Government" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 8. Get Entries by Suspended Status
```bash
# Get non-suspended entries
curl -X GET "http://localhost:2000/exempt-list/suspended/false" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get suspended entries
curl -X GET "http://localhost:2000/exempt-list/suspended/true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 9. Update Entry by Registration Number (Admin Only)
```bash
curl -X PUT "http://localhost:2000/exempt-list/ABC123" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "OWNER_NAME": "John Doe Updated",
    "CONTACT_NUMBER": "01712345679",
    "COMMENTS": "Updated official vehicle",
    "SUSPENDED": true,
    "DATE_CREATED": "2025-12-12T14:00:00"
  }'
```

### 10. Update Entry with Image (Admin Only)
```bash
curl -X PUT "http://localhost:2000/exempt-list/ABC123" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "OWNER_NAME": "John Doe Updated",
    "PIC": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg=="
  }'
```

### 11. Delete Entry by Registration Number (Admin Only)
```bash
curl -X DELETE "http://localhost:2000/exempt-list/ABC123" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Utility Endpoints

### 12. Health Check
```bash
curl -X GET "http://localhost:2000/health"
```

### 13. API Information
```bash
curl -X GET "http://localhost:2000/"
```

## Error Testing

### 14. Try to Access Protected Endpoint Without Token
```bash
curl -X GET "http://localhost:2000/exempt-list/"
```

### 15. Try to Create Entry as User (Should Fail)
```bash
# First login as user and get token
curl -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user",
    "password": "user123"
  }'

# Then try to create (should get 403 Forbidden)
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer USER_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "FAIL123",
    "OWNER_NAME": "Test User"
  }'
```

### 16. Try to Create Duplicate Registration Number
```bash
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "ABC123",
    "OWNER_NAME": "Duplicate Test"
  }'
```

### 17. Try to Get Non-existent Registration Number
```bash
curl -X GET "http://localhost:2000/exempt-list/reg/NONEXISTENT123" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Complete Test Workflow

### Step 1: Login and Get Token
```bash
TOKEN=$(curl -s -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }' | jq -r '.access_token')

echo "Token: $TOKEN"
```

### Step 2: Create Multiple Entries
```bash
# Create first entry
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "GOV001",
    "OWNER_NAME": "Government Official",
    "OWNER_GROUP": "Government",
    "REFERENCE": "GOV-REF-001",
    "CONTACT_NUMBER": "01712345678",
    "APPROVED_BY": "Chief Admin",
    "COMMENTS": "Prime Minister Office"
  }'

# Create second entry
curl -X POST "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "REG_NUMBER": "EMG001",
    "OWNER_NAME": "Emergency Service",
    "OWNER_GROUP": "Emergency",
    "REFERENCE": "EMG-REF-001",
    "CONTACT_NUMBER": "01798765432",
    "APPROVED_BY": "Emergency Chief",
    "COMMENTS": "Fire Service Vehicle"
  }'
```

### Step 3: Query Data
```bash
# Get all entries
curl -X GET "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer $TOKEN"

# Get by group
curl -X GET "http://localhost:2000/exempt-list/group/Government" \
  -H "Authorization: Bearer $TOKEN"
```

## Notes

1. Replace `YOUR_ACCESS_TOKEN` with the actual token received from login
2. Replace `localhost:2000` with your server URL if deployed elsewhere
3. The base64 string in the PIC field is a 1x1 pixel transparent PNG for testing
4. All admin-only operations (POST, PUT, DELETE) require admin role
5. Regular users can only perform GET operations
6. Tokens expire after 30 minutes by default
