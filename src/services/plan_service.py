"""Service for savings plan generation."""

from datetime import datetime
from typing import Any, Dict, List

from flask import url_for

from src.excel_generator import ExcelGenerator
from src.generator import SavingsPlanGenerator
from src.services.file_service import FileService


class PlanService:
    """Handles savings plan generation business logic."""

    def __init__(self, upload_folder: str = "generated_files"):
        """
        Initialize plan service.

        Args:
            upload_folder: Folder to store generated files
        """
        self.file_service = FileService(upload_folder)

    def generate_plan(self, target: int, days: int, amounts: List[int]) -> Dict[str, Any]:
        """
        Generate complete savings plan.

        Args:
            target: Target amount to save
            days: Number of days
            amounts: List of available amounts

        Returns:
            Dictionary with success status, filename, download URL, and statistics
        """
        # Generate plan
        generator = SavingsPlanGenerator(target, days, amounts)
        plan, stats = generator.generate()

        # Generate Excel file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"savings_plan_{timestamp}.xlsx"
        filepath = self.file_service.get_file_path(filename)

        excel_gen = ExcelGenerator(plan, target, days, amounts)
        excel_gen.generate(filepath)

        # Return success response
        return {
            "success": True,
            "filename": filename,
            "download_url": url_for("api.download_file", filename=filename),
            "stats": {
                "total_days": stats["total_days"],
                "total_amount": stats["total_amount"],
                "equity_ratio": round(stats["equity_ratio"], 2),
                "breakdown": stats["breakdown"],
            },
        }

    def validate_feasibility(self, target: int, days: int, amounts: List[int]) -> Dict[str, Any]:
        """
        Validate if plan is feasible.

        Args:
            target: Target amount
            days: Number of days
            amounts: Available amounts

        Returns:
            Dictionary with feasibility information
        """
        generator = SavingsPlanGenerator(target, days, amounts)
        feasibility = generator.get_feasibility_info()

        return {
            "min_possible": feasibility["min_possible"],
            "max_possible": feasibility["max_possible"],
            "average_needed": round(feasibility["average_needed"], 2),
        }
