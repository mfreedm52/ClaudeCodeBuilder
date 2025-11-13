#!/usr/bin/env python3
"""
A simple Hello World program to test Claude Code functionality.
"""


def greet(name="World"):
    """
    Returns a greeting message.
    
    Args:
        name (str): The name to greet. Defaults to "World".
    
    Returns:
        str: A greeting message.
    """
    return f"Hello, {name}!"


def main():
    """Main function to run the greeting."""
    message = greet()
    print(message)
    
    # Demonstrate custom greeting
    custom_message = greet("Claude Code")
    print(custom_message)


if __name__ == "__main__":
    main()
