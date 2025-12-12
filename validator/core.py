"""
Core validation functionality
"""
import re
from typing import Any, Callable, Dict, List, Optional


class ValidationError(Exception):
    """
    Raised when validation fails.
    
    Args:
        message: Error description
        field: Field name that failed validation
        
    Example:
        >>> raise ValidationError("Invalid email", "email")
    """
    
    def __init__(self, message: str, field: Optional[str] = None):
        self.message = message
        self.field = field
        super().__init__(f"{field}: {message}" if field else message)


class Validator:
    """
    A chainable data validator.
    
    Args:
        data: Data dictionary to validate
        
    Example:
        >>> v = Validator({"email": "test@example.com"})
        >>> v.field("email").required().email()
        >>> v.validate()
    """
    
    def __init__(self, data: Dict[str, Any]):
        self.data = data
        self._rules: Dict[str, List[Callable]] = {}
        self._current_field: Optional[str] = None
        self._errors: List[ValidationError] = []
    
    def field(self, name: str) -> 'Validator':
        """
        Select a field to validate.
        
        Args:
            name: Field name
            
        Returns:
            Self for method chaining
        """
        self._current_field = name
        if name not in self._rules:
            self._rules[name] = []
        return self
    
    def required(self) -> 'Validator':
        """
        Add required validation rule.
        
        Returns:
            Self for method chaining
        """
        def check(value: Any) -> Optional[str]:
            if value is None or value == "":
                return "This field is required"
            return None
        
        self._rules[self._current_field].append(check)
        return self
    
    def email(self) -> 'Validator':
        """
        Add email format validation rule.
        
        Returns:
            Self for method chaining
        """
        def check(value: Any) -> Optional[str]:
            if value and not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', str(value)):
                return "Invalid email format"
            return None
        
        self._rules[self._current_field].append(check)
        return self
    
    def min_length(self, length: int) -> 'Validator':
        """
        Add minimum length validation rule.
        
        Args:
            length: Minimum required length
            
        Returns:
            Self for method chaining
        """
        def check(value: Any) -> Optional[str]:
            if value and len(str(value)) < length:
                return f"Must be at least {length} characters"
            return None
        
        self._rules[self._current_field].append(check)
        return self
    
    def max_length(self, length: int) -> 'Validator':
        """
        Add maximum length validation rule.
        
        Args:
            length: Maximum allowed length
            
        Returns:
            Self for method chaining
        """
        def check(value: Any) -> Optional[str]:
            if value and len(str(value)) > length:
                return f"Must be at most {length} characters"
            return None
        
        self._rules[self._current_field].append(check)
        return self
    
    def validate(self) -> bool:
        """
        Run all validation rules.
        
        Returns:
            True if all validations pass
            
        Raises:
            ValidationError: If any validation fails
        """
        self._errors = []
        
        for field, rules in self._rules.items():
            value = self.data.get(field)
            for rule in rules:
                error = rule(value)
                if error:
                    self._errors.append(ValidationError(error, field))
        
        if self._errors:
            raise self._errors[0]
        
        return True
    
    def errors(self) -> List[ValidationError]:
        """
        Get all validation errors.
        
        Returns:
            List of validation errors
        """
        return self._errors


def required(value: Any) -> bool:
    """
    Check if value is present.
    
    Args:
        value: Value to check
        
    Returns:
        True if value is present
    """
    return value is not None and value != ""


def email(value: str) -> bool:
    """
    Check if value is valid email format.
    
    Args:
        value: Email string to validate
        
    Returns:
        True if valid email format
    """
    if not value:
        return True
    return bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', value))


def min_length(value: str, length: int) -> bool:
    """
    Check if value meets minimum length.
    
    Args:
        value: String to check
        length: Minimum length
        
    Returns:
        True if meets minimum length
    """
    if not value:
        return True
    return len(str(value)) >= length

