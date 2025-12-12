"""
Tests for core validation functionality
"""
import unittest
from validator import Validator, ValidationError, required, email, min_length


class TestValidator(unittest.TestCase):
    """Tests for Validator class"""
    
    def test_required_pass(self):
        """Test required validation passes"""
        v = Validator({"name": "John"})
        v.field("name").required()
        self.assertTrue(v.validate())
    
    def test_required_fail(self):
        """Test required validation fails"""
        v = Validator({"name": ""})
        v.field("name").required()
        with self.assertRaises(ValidationError):
            v.validate()
    
    def test_email_pass(self):
        """Test email validation passes"""
        v = Validator({"email": "test@example.com"})
        v.field("email").email()
        self.assertTrue(v.validate())
    
    def test_email_fail(self):
        """Test email validation fails"""
        v = Validator({"email": "invalid-email"})
        v.field("email").email()
        with self.assertRaises(ValidationError):
            v.validate()
    
    def test_min_length_pass(self):
        """Test min_length validation passes"""
        v = Validator({"password": "123456"})
        v.field("password").min_length(6)
        self.assertTrue(v.validate())
    
    def test_min_length_fail(self):
        """Test min_length validation fails"""
        v = Validator({"password": "123"})
        v.field("password").min_length(6)
        with self.assertRaises(ValidationError):
            v.validate()
    
    def test_chained_rules(self):
        """Test multiple chained rules"""
        v = Validator({"email": "test@example.com"})
        v.field("email").required().email()
        self.assertTrue(v.validate())


class TestHelperFunctions(unittest.TestCase):
    """Tests for helper functions"""
    
    def test_required_function(self):
        """Test required helper"""
        self.assertTrue(required("value"))
        self.assertFalse(required(""))
        self.assertFalse(required(None))
    
    def test_email_function(self):
        """Test email helper"""
        self.assertTrue(email("test@example.com"))
        self.assertFalse(email("invalid"))
    
    def test_min_length_function(self):
        """Test min_length helper"""
        self.assertTrue(min_length("hello", 3))
        self.assertFalse(min_length("hi", 3))


if __name__ == "__main__":
    unittest.main()

