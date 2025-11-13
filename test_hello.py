#!/usr/bin/env python3
"""
Unit tests for the hello.py module.
"""

import unittest
from hello import greet


class TestGreet(unittest.TestCase):
    """Test cases for the greet function."""
    
    def test_greet_default(self):
        """Test greet function with default parameter."""
        result = greet()
        self.assertEqual(result, "Hello, World!")
    
    def test_greet_custom_name(self):
        """Test greet function with custom name."""
        result = greet("Claude Code")
        self.assertEqual(result, "Hello, Claude Code!")
    
    def test_greet_empty_string(self):
        """Test greet function with empty string."""
        result = greet("")
        self.assertEqual(result, "Hello, !")


if __name__ == "__main__":
    unittest.main()
