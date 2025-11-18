.PHONY: help install run test clean migrate lint format

help:
	@echo "CROPSENSUS - Makefile Commands"
	@echo ""
	@echo "  make install     - Install dependencies"
	@echo "  make run         - Run the API server"
	@echo "  make test        - Run tests"
	@echo "  make lint        - Run linter"
	@echo "  make format      - Format code with black"
	@echo "  make migrate     - Run database migrations"
	@echo "  make clean       - Clean generated files"
	@echo ""

install:
	pip install -r requirements.txt

run:
	python run.py

test:
	pytest tests/ -v

lint:
	flake8 src/ tests/

format:
	black src/ tests/

migrate:
	alembic upgrade head

migrate-create:
	@read -p "Enter migration message: " msg; \
	alembic revision --autogenerate -m "$$msg"

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} +
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov

