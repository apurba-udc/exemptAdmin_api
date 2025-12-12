# Exempt List API - Docker Management
.PHONY: help build run stop logs clean test

# Default target
help: ## Show this help message
	@echo "Exempt List Management API - Docker Commands"
	@echo "============================================="
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

build: ## Build the Docker image
	docker build -t exempt-list-api:latest .

run: ## Run the application with Docker Compose
	docker compose up -d

stop: ## Stop the application
	docker compose down

logs: ## View application logs
	docker compose logs -f exempt-api

restart: ## Restart the application
	docker compose restart

status: ## Show container status
	docker compose ps

test: ## Run a quick test of the API
	@echo "Testing API health endpoint..."
	@curl -f http://localhost:2000/health 2>/dev/null && echo " ✅ API is healthy!" || echo " ❌ API not accessible"

clean: ## Remove containers and images
	docker compose down -v
	docker rmi exempt-list-api:latest 2>/dev/null || true

shell: ## Access container shell
	docker compose exec exempt-api bash

db-test: ## Test database connectivity from container
	docker compose exec exempt-api python3 -c "from database import engine; print('Testing DB...'); engine.connect(); print('✅ Database connected!')"

deploy: build run ## Build and deploy the application
	@echo "🚀 Application deployed!"
	@echo "📍 API: http://localhost:2000"
	@echo "📖 Docs: http://localhost:2000/docs"

# Development commands
dev-build: ## Build image with development tag
	docker build -t exempt-list-api:dev .

dev-run: ## Run with development settings
	docker run -d --name exempt-api-dev -p 2001:2000 \
		--env-file environment.template \
		exempt-list-api:dev

dev-stop: ## Stop development container
	docker stop exempt-api-dev 2>/dev/null || true
	docker rm exempt-api-dev 2>/dev/null || true
