#!/usr/bin/env python3
"""Simple test script for PDB debugging."""

def calculate_total(items):
    """Calculate total of items."""
    total = 0
    for item in items:
        total += item
    return total

def main():
    """Main function."""
    expenses = [45.50, 120.00, 32.75, 89.25]
    result = calculate_total(expenses)
    print(f"Total expenses: ${result:.2f}")
    return result

if __name__ == "__main__":
    main()
