"""Input validation for savings plan parameters."""
from typing import Any, Dict, List


class ValidationError(Exception):
    """Custom exception for validation errors."""

    pass


class SavingsPlanValidator:
    """Validates savings plan input parameters."""

    @staticmethod
    def validate_target_amount(target: int) -> None:
        """
        Validate target savings amount.

        Args:
            target: Target amount to save

        Raises:
            ValidationError: If target is invalid
        """
        if target <= 0:
            raise ValidationError("Target amount must be greater than 0")

    @staticmethod
    def validate_days(days: int) -> None:
        """
        Validate number of days.

        Args:
            days: Number of days for the savings plan

        Raises:
            ValidationError: If days is invalid
        """
        if days <= 0:
            raise ValidationError("Number of days must be greater than 0")

        if days > 3650:
            raise ValidationError("Number of days cannot exceed 3650 (10 years)")

    @staticmethod
    def validate_amounts(amounts: List[int]) -> None:
        """
        Validate available amounts list.

        Args:
            amounts: List of available daily amounts

        Raises:
            ValidationError: If amounts list is invalid
        """
        if not amounts:
            raise ValidationError("At least one amount must be provided")

        if any(amount <= 0 for amount in amounts):
            raise ValidationError("All amounts must be greater than 0")

        if len(amounts) > 50:
            raise ValidationError("Maximum 50 different amounts allowed")

    @staticmethod
    def validate_feasibility(
        target: int, days: int, amounts: List[int]
    ) -> Dict[str, Any]:
        """
        Check if the target is mathematically achievable.

        Args:
            target: Target amount to save
            days: Number of days
            amounts: List of available amounts

        Returns:
            Dictionary with validation result and details

        Raises:
            ValidationError: If target is not achievable
        """
        min_possible = min(amounts) * days
        max_possible = max(amounts) * days
        average_needed = target / days

        if target < min_possible:
            raise ValidationError(
                f"Target ${target:,} is too low. "
                f"Minimum possible with {days} days: ${min_possible:,}"
            )

        if target > max_possible:
            raise ValidationError(
                f"Target ${target:,} is too high. "
                f"Maximum possible with {days} days: ${max_possible:,}"
            )

        return {
            "is_valid": True,
            "min_possible": min_possible,
            "max_possible": max_possible,
            "average_needed": average_needed,
        }

    @classmethod
    def validate_all(cls, target: int, days: int, amounts: List[int]) -> Dict[str, Any]:
        """
        Run all validations.

        Args:
            target: Target amount to save
            days: Number of days
            amounts: List of available amounts

        Returns:
            Dictionary with validation results

        Raises:
            ValidationError: If any validation fails
        """
        cls.validate_target_amount(target)
        cls.validate_days(days)
        cls.validate_amounts(amounts)
        return cls.validate_feasibility(target, days, amounts)
