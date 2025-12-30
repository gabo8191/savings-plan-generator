"""Core calculation logic for optimal savings distribution."""
import random
from collections import Counter
from typing import Any, Dict, List, Optional


class SavingsCalculator:
    """Calculates optimal distribution of savings amounts."""

    def __init__(self, amounts: List[int], target: int, days: int):
        """
        Initialize calculator.

        Args:
            amounts: List of available daily amounts
            target: Target amount to save
            days: Number of days for the plan
        """
        self.amounts = sorted(amounts)
        self.target = target
        self.days = days

    def calculate_optimal_distribution(
        self, max_attempts: int = 200
    ) -> Optional[Dict[int, int]]:
        """
        Calculate the most equitable distribution using heuristic approach.

        Args:
            max_attempts: Maximum number of attempts per base level

        Returns:
            Dictionary mapping amount to number of occurrences, or None if no solution
        """
        n = len(self.amounts)

        for min_occurrences in range(self.days // n, -1, -1):
            distribution = {amount: min_occurrences for amount in self.amounts}
            days_used = min_occurrences * n
            current_sum = sum(amount * min_occurrences for amount in self.amounts)

            for _ in range(max_attempts):
                temp_dist = distribution.copy()
                temp_sum = current_sum
                temp_days = days_used

                while temp_days < self.days and temp_sum < self.target:
                    current_remaining = self.target - temp_sum
                    days_left = self.days - temp_days

                    if days_left == 1:
                        if current_remaining in self.amounts:
                            temp_dist[current_remaining] += 1
                            temp_sum += current_remaining
                            temp_days += 1
                            break
                        break

                    min_needed = current_remaining - max(self.amounts) * (days_left - 1)
                    max_allowed = current_remaining - min(self.amounts) * (days_left - 1)

                    options = [
                        amount
                        for amount in self.amounts
                        if min_needed <= amount <= max_allowed
                    ]

                    if not options:
                        break

                    chosen_amount = random.choice(options)
                    temp_dist[chosen_amount] += 1
                    temp_sum += chosen_amount
                    temp_days += 1

                if temp_sum == self.target and temp_days == self.days:
                    return temp_dist

        return None

    def generate_fallback_plan(self) -> Optional[List[int]]:
        """
        Generate plan using simple greedy algorithm as fallback.

        Returns:
            List of daily amounts, or None if no solution found
        """
        plan = []
        current_sum = 0

        for day in range(self.days):
            remaining = self.target - current_sum
            days_left = self.days - day

            if days_left == 1:
                if remaining in self.amounts:
                    plan.append(remaining)
                    current_sum += remaining
                else:
                    return None
            else:
                min_needed = remaining - max(self.amounts) * (days_left - 1)
                max_allowed = remaining - min(self.amounts) * (days_left - 1)

                options = [
                    amount
                    for amount in self.amounts
                    if min_needed <= amount <= max_allowed
                ]

                if options:
                    chosen_amount = random.choice(options)
                    plan.append(chosen_amount)
                    current_sum += chosen_amount
                else:
                    return None

        if len(plan) == self.days and sum(plan) == self.target:
            return plan

        return None

    def calculate_equity_ratio(self, distribution: Dict[int, int]) -> float:
        """
        Calculate equity ratio (lower is better, 1.0 is perfect).

        Args:
            distribution: Distribution dictionary

        Returns:
            Equity ratio
        """
        values = list(distribution.values())
        if not values or min(values) == 0:
            return float("inf")

        return max(values) / min(values)

    def get_distribution_stats(self, plan: List[int]) -> Dict[str, Any]:
        """
        Get statistics about the distribution.

        Args:
            plan: List of daily amounts

        Returns:
            Dictionary with distribution statistics
        """
        counter = Counter(plan)
        distribution = {amount: counter.get(amount, 0) for amount in self.amounts}

        total_days = len(plan)
        total_amount = sum(plan)

        stats = {
            "total_days": total_days,
            "total_amount": total_amount,
            "distribution": distribution,
            "equity_ratio": self.calculate_equity_ratio(distribution),
            "breakdown": [],
        }

        for amount in sorted(self.amounts, reverse=True):
            if amount in counter:
                count = counter[amount]
                percentage = (count / total_days) * 100
                subtotal = amount * count

                stats["breakdown"].append(
                    {
                        "amount": amount,
                        "count": count,
                        "percentage": percentage,
                        "subtotal": subtotal,
                    }
                )

        return stats
