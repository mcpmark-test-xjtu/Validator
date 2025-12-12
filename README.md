# Validator

A simple data validation library for Python.

## Features

- Chainable validation rules
- Built-in validators (required, email, min_length)
- Custom error messages
- Easy to extend

## Installation

```bash
pip install -e .
```

## Usage

```python
from validator import Validator, ValidationError

# Create validator
v = Validator({
    "email": "user@example.com",
    "password": "secret123"
})

# Add rules
v.field("email").required().email()
v.field("password").required().min_length(6)

# Validate
try:
    v.validate()
    print("Valid!")
except ValidationError as e:
    print(f"Error: {e}")
```

## API Reference

- `Validator.field(name)` - Select field
- `Validator.required()` - Require field
- `Validator.email()` - Validate email format
- `Validator.min_length(n)` - Minimum length

## License

MIT License

