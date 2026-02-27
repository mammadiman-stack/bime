# Detect docker compose command
DOCKER_COMPOSE := $(shell command -v docker-compose 2>/dev/null)

ifndef DOCKER_COMPOSE
DOCKER_COMPOSE := $(shell command -v docker 2>/dev/null)
DOCKER_COMPOSE := $(DOCKER_COMPOSE) compose
endif

up: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose.yml up -d

up-build: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose.yml up --build -d

down: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose.yml down

down-v: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose.yml down -v

up-dependency: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose-dependency.yml up -d

down-dependency: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose-dependency.yml down

down-dependency-v: check-env
	$(DOCKER_COMPOSE) --env-file code/.env -f deployment/docker/docker-compose-dependency.yml down -v

check-env:
	@if [ ! -f code/.env ]; then \
		echo "Error: code/.env file not found"; \
		exit 1; \
	fi