# Backend API

FastAPI-based backend service for organization management.

## Features

- 🚀 FastAPI framework for high performance
- 📝 Automatic API documentation with Swagger
- 🔒 Authentication and authorization
- 🗄️ Database integration with SQLAlchemy
- 🔄 Async support for better performance
- 🧪 Comprehensive testing with pytest

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
python main.py
```

The API will be available at http://localhost:8000

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
├── app/
│   ├── api/           # API route handlers
│   ├── core/          # Core functionality
│   ├── models/        # Database models
│   ├── schemas/       # Pydantic schemas
│   └── services/      # Business logic
├── tests/             # Test files
├── alembic/           # Database migrations
└── requirements.txt   # Python dependencies
```

## Development

```bash
# Run tests
pytest

# Format code
black .

# Lint code
flake8 .
```

## License

MIT License
