"""Utility functions for formatting and parsing."""
from typing import List


def parse_amounts_string(amounts_str: str) -> List[int]:
    """
    Parse comma-separated amounts string.

    Args:
        amounts_str: String like "500, 1000, 5000"

    Returns:
        List of integer amounts

    Raises:
        ValueError: If parsing fails
    """
    try:
        amounts = [int(x.strip()) for x in amounts_str.split(",")]
        return amounts
    except ValueError as e:
        raise ValueError(f"Invalid amounts format: {str(e)}")
