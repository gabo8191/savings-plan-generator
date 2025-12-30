.PHONY: help install dev-install format lint test clean run

help:
	@echo "Available commands:"
	@echo "  make install      - Install production dependencies"
	@echo "  make dev-install  - Install development dependencies"
	@echo "  make format       - Format code with black and isort"
	@echo "  make lint         - Run all linters (flake8, pylint, mypy)"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Remove cache and build files"
	@echo "  make run          - Run the application"

install:
	pip install -r requirements.txt

dev-install:
	pip install -r requirements.txt
	pip install black flake8 isort mypy pylint pre-commit

format:
	@echo "Running black..."
	black src/ app.py config.py
	@echo "Running isort..."
	isort src/ app.py config.py
	@echo "✓ Code formatted successfully"

lint:
	@echo "Running flake8..."
	flake8 src/ app.py config.py
	@echo "Running pylint..."
	pylint src/ app.py config.py || true
	@echo "Running mypy..."
	mypy src/ app.py config.py || true
	@echo "✓ Linting complete"

test:
	@echo "Running tests..."
	pytest tests/ -v --cov=src --cov-report=term-missing

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -rf build/ dist/ .coverage htmlcov/
	@echo "✓ Cleanup complete"

run:
	python app.py

pre-commit-install:
	pre-commit install

pre-commit-run:
	pre-commit run --all-files
