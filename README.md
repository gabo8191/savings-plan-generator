# Savings Plan Generator

Web application that generates optimized daily savings plans and exports them to Excel.

## Installation

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run application
python app.py

# Or using make
make run
```

Access at: `http://localhost:5000`

## Development

### Setup Development Environment

```bash
# Install dev dependencies
make dev-install

# Install pre-commit hooks
make pre-commit-install
```

### Code Quality

```bash
# Format code
make format

# Run linters
make lint

# Clean cache files
make clean
```

### Available Make Commands

- `make install` - Install production dependencies
- `make dev-install` - Install development dependencies
- `make format` - Format code with black and isort
- `make lint` - Run all linters (flake8, pylint, mypy)
- `make clean` - Remove cache and build files
- `make run` - Run the application
- `make pre-commit-install` - Install pre-commit hooks
- `make pre-commit-run` - Run pre-commit on all files

## Project Structure

```
├── src/
│   ├── routes/          # Flask blueprints
│   ├── services/        # Business logic
│   ├── utils/           # Utilities
│   └── [core modules]
├── templates/           # HTML templates
├── static/              # CSS and JS
├── app.py              # Application entry
├── config.py           # Configuration
├── setup.cfg           # Linting configuration
├── pyproject.toml      # Build and tool configuration
├── .pre-commit-config.yaml  # Pre-commit hooks
└── Makefile            # Development commands
```

## Configuration Files

- **setup.cfg** - Central configuration for flake8, mypy, isort, pytest
- **pyproject.toml** - Configuration for black, isort, pylint, mypy
- **.pre-commit-config.yaml** - Git pre-commit hooks
- **.pylintrc** - Pylint specific configuration
- **.editorconfig** - Editor configuration for consistent coding style

## API Endpoints

**Generate Plan**

```http
POST /api/generate
Parameters: target, days, amounts
```

**Download File**

```http
GET /api/download/<filename>
```

**Health Check**

```http
GET /api/health
```

## Environment Variables

```bash
SECRET_KEY=your-secret-key
FLASK_ENV=production
MAX_FILE_AGE_HOURS=24
```

## License

MIT
