"""Savings plan generation orchestrator."""

import random
from typing import Any, Dict, List, Tuple

from src.calculator import SavingsCalculator
from src.validators import SavingsPlanValidator, ValidationError


class SavingsPlanGenerator:
    """Orchestrates the generation of a complete savings plan."""

    def __init__(self, target: int, days: int, amounts: List[int]):
        """
        Initialize generator.

        Args:
            target: Target amount to save
            days: Number of days
            amounts: List of available amounts

        Raises:
            ValidationError: If parameters are invalid
        """
        SavingsPlanValidator.validate_all(target, days, amounts)

        self.target = target
        self.days = days
        self.amounts = sorted(amounts)
        self.calculator = SavingsCalculator(self.amounts, target, days)

    def generate(self, max_attempts: int = 50) -> Tuple[List[int], Dict[str, Any]]:
        """
        Generate a complete savings plan.

        Args:
            max_attempts: Maximum attempts to find optimal solution

        Returns:
            Tuple of (plan list, statistics dictionary)

        Raises:
            ValidationError: If no valid plan can be generated
        """
        best_distribution = None

        for _ in range(max_attempts):
            distribution = self.calculator.calculate_optimal_distribution()

            if distribution is not None:
                best_distribution = distribution
                break

        if best_distribution is not None:
            plan = self._generate_plan_from_distribution(best_distribution)
        else:
            plan = self.calculator.generate_fallback_plan()

        if plan is None or len(plan) != self.days or sum(plan) != self.target:
            raise ValidationError(
                "Unable to generate a valid plan. Try adjusting the target amount "
                "or adding intermediate amounts to the available amounts list."
            )

        random.shuffle(plan)
        stats = self.calculator.get_distribution_stats(plan)

        return plan, stats

    def _generate_plan_from_distribution(self, distribution: Dict[int, int]) -> List[int]:
        """
        Generate a randomized plan from a distribution.

        Args:
            distribution: Dictionary mapping amount to occurrences

        Returns:
            List of daily amounts
        """
        plan = []
        for amount, count in distribution.items():
            plan.extend([amount] * count)

        random.shuffle(plan)
        return plan

    def get_feasibility_info(self) -> Dict[str, Any]:
        """
        Get feasibility information for the current parameters.

        Returns:
            Dictionary with feasibility information
        """
        return SavingsPlanValidator.validate_feasibility(self.target, self.days, self.amounts)
