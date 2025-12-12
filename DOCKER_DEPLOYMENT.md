# Docker Deployment Guide

Complete guide for deploying the Exempt List Management API using Docker containers.

## 📋 Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- Access to Microsoft SQL Server database

## 🚀 Quick Start with Docker Compose

### 1. **Environment Configuration**

Copy the environment template and customize:
```bash
cp environment.template .env
nano .env  # Edit with your database credentials
```

### 2. **Start the Application**

```bash
# Build and start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Check health status
docker-compose ps
```

### 3. **Access the API**

- **API Base URL**: http://localhost:2000
- **API Documentation**: http://localhost:2000/docs
- **Health Check**: http://localhost:2000/health

## 🛠️ Manual Docker Commands

### Build the Image

```bash
# Build the Docker image
docker build -t exempt-list-api:latest .

# Build with specific tag
docker build -t exempt-list-api:v1.0 .
```

### Run Container Manually

```bash
# Run with environment variables
docker run -d \
  --name exempt-list-api \
  -p 2000:2000 \
  -e SECRET_KEY="your-secret-key" \
  -e DB_SERVER="115.127.158.186" \
  -e DB_NAME="ZAKTOLL" \
  -e DB_USER="exemptadmin" \
  -e DB_PASSWORD="KFZ=123P" \
  exempt-list-api:latest

# Run with environment file
docker run -d \
  --name exempt-list-api \
  -p 2000:2000 \
  --env-file .env \
  exempt-list-api:latest
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `SECRET_KEY` | JWT secret key | - | ✅ |
| `DB_SERVER` | MSSQL server host | `115.127.158.186` | ✅ |
| `DB_NAME` | Database name | `ZAKTOLL` | ✅ |
| `DB_USER` | Database username | `exemptadmin` | ✅ |
| `DB_PASSWORD` | Database password | - | ✅ |
| `DB_DRIVER` | ODBC driver name | `ODBC Driver 18 for SQL Server` | ✅ |
| `API_HOST` | API bind host | `0.0.0.0` | ❌ |
| `API_PORT` | API port | `2000` | ❌ |

### Docker Compose Override

Create `docker-compose.override.yml` for local customizations:

```yaml
version: '3.8'
services:
  exempt-api:
    ports:
      - "3000:2000"  # Use different host port
    environment:
      - SECRET_KEY=my-local-secret-key
    volumes:
      - ./logs:/app/logs  # Mount logs directory
```

## 🔍 Monitoring and Troubleshooting

### View Logs

```bash
# View all logs
docker-compose logs exempt-api

# Follow real-time logs
docker-compose logs -f exempt-api

# View last 100 lines
docker-compose logs --tail=100 exempt-api
```

### Container Health

```bash
# Check container status
docker-compose ps

# Check health status
docker inspect --format='{{.State.Health.Status}}' exempt-list-api

# Get detailed health info
docker inspect exempt-list-api | jq '.[0].State.Health'
```

### Database Connection Test

```bash
# Execute command inside container
docker-compose exec exempt-api python3 -c "
import urllib.parse
from sqlalchemy import create_engine, text
print('Testing database connection...')
# Connection test code here
"
```

### Interactive Debugging

```bash
# Access container shell
docker-compose exec exempt-api bash

# Run Python shell inside container
docker-compose exec exempt-api python3
```

## 🔄 Container Management

### Start/Stop Operations

```bash
# Start services
docker-compose start

# Stop services
docker-compose stop

# Restart services
docker-compose restart

# Stop and remove containers
docker-compose down

# Stop, remove containers, and volumes
docker-compose down -v
```

### Updates and Rebuilds

```bash
# Pull latest code and rebuild
git pull origin main
docker-compose build --no-cache
docker-compose up -d

# Force recreate containers
docker-compose up -d --force-recreate
```

## 🚀 Production Deployment

### Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'
services:
  exempt-api:
    build: .
    container_name: exempt-list-api-prod
    restart: always
    ports:
      - "2000:2000"
    environment:
      - SECRET_KEY=${SECRET_KEY}
      - DB_SERVER=${DB_SERVER}
      - DB_NAME=${DB_NAME}
      - DB_USER=${DB_USER}
      - DB_PASSWORD=${DB_PASSWORD}
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
    logging:
      driver: "json-file"
      options:
        max-size: "50m"
        max-file: "5"
    networks:
      - exempt-api-network

networks:
  exempt-api-network:
    driver: bridge
```

Run production version:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Production Security

1. **Use secrets for sensitive data:**
```bash
echo "your-secret-key" | docker secret create jwt_secret -
```

2. **Run with read-only filesystem:**
```yaml
security_opt:
  - no-new-privileges:true
read_only: true
tmpfs:
  - /tmp
  - /app/logs
```

3. **Use specific user ID:**
```yaml
user: "1001:1001"
```

### Reverse Proxy Setup (Nginx)

Create `nginx.conf`:
```nginx
upstream exempt_api {
    server localhost:2000;
}

server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://exempt_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 🧪 Testing the Deployment

### Health Check

```bash
curl http://localhost:2000/health
```

### API Test

```bash
# Login
TOKEN=$(curl -s -X POST "http://localhost:2000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}' \
  | jq -r '.access_token')

# Test API
curl -X GET "http://localhost:2000/exempt-list/" \
  -H "Authorization: Bearer $TOKEN"
```

## 🔧 Maintenance

### Backup

```bash
# Backup container data
docker run --rm -v exempt-list-api_data:/data \
  -v $(pwd):/backup alpine tar czf /backup/backup.tar.gz -C /data .
```

### Log Rotation

Configure logrotate for container logs:
```bash
/var/lib/docker/containers/*/*.log {
    daily
    rotate 7
    compress
    size=50M
    missingok
    notifempty
    create 644 root root
}
```

## 🐛 Common Issues

### Port Already in Use
```bash
# Find process using port 2000
sudo netstat -tulpn | grep :2000
sudo lsof -i :2000

# Kill process
sudo kill -9 <PID>
```

### Database Connection Issues
```bash
# Check network connectivity
docker-compose exec exempt-api ping 115.127.158.186

# Verify ODBC drivers
docker-compose exec exempt-api odbcinst -j
```

### Permission Issues
```bash
# Fix file permissions
sudo chown -R 1001:1001 /path/to/app
sudo chmod -R 755 /path/to/app
```

This Docker deployment provides a complete containerized solution for the Exempt List Management API with production-ready features and comprehensive monitoring capabilities.
