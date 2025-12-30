"""Excel file generation for savings plans."""

import math
from collections import Counter
from typing import List

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


class ExcelGenerator:
    """Generates formatted Excel files for savings plans with iOS-inspired design."""

    # iOS-inspired clean color palette
    HEADER_FILL = PatternFill(
        start_color="F2F2F7", end_color="F2F2F7", fill_type="solid"
    )
    HEADER_FONT = Font(bold=True, color="000000", size=11, name="SF Pro Display")
    TITLE_FILL = PatternFill(
        start_color="FFFFFF", end_color="FFFFFF", fill_type="solid"
    )
    TITLE_FONT = Font(bold=True, size=20, color="000000", name="SF Pro Display")
    SUBTITLE_FONT = Font(bold=False, size=14, color="007AFF", name="SF Pro Display")
    GRAND_TOTAL_FILL = PatternFill(
        start_color="007AFF", end_color="007AFF", fill_type="solid"
    )
    GRAND_TOTAL_FONT = Font(bold=True, size=13, color="FFFFFF", name="SF Pro Display")
    STATS_HEADER_FILL = PatternFill(
        start_color="F2F2F7", end_color="F2F2F7", fill_type="solid"
    )
    STATS_HEADER_FONT = Font(bold=True, size=12, color="000000", name="SF Pro Display")
    ALTERNATING_FILL = PatternFill(
        start_color="FAFAFA", end_color="FAFAFA", fill_type="solid"
    )
    STATS_FILL = PatternFill(
        start_color="F2F2F7", end_color="F2F2F7", fill_type="solid"
    )

    CELL_BORDER = Border(
        left=Side(style="thin", color="E5E5EA"),
        right=Side(style="thin", color="E5E5EA"),
        top=Side(style="thin", color="E5E5EA"),
        bottom=Side(style="thin", color="E5E5EA"),
    )

    def __init__(self, plan: List[int], target: int, days: int, amounts: List[int]):
        """
        Initialize Excel generator.

        Args:
            plan: List of daily amounts
            target: Target amount
            days: Number of days
            amounts: Available amounts
        """
        self.plan = plan
        self.target = target
        self.days = days
        self.amounts = sorted(amounts)
        self.counter = Counter(plan)

    def generate(self, filename: str, num_columns: int = 10) -> str:
        """
        Generate Excel file with clean iOS-inspired design.

        Args:
            filename: Output filename
            num_columns: Number of columns in the table

        Returns:
            Path to generated file
        """
        wb = Workbook()
        ws = wb.active
        ws.title = "Savings Plan"

        num_rows = math.ceil(self.days / num_columns)

        for col in range(1, num_columns + 1):
            ws.column_dimensions[chr(64 + col)].width = 14

        self._add_title(ws, num_columns)
        self._add_target(ws, num_columns)
        ws.row_dimensions[3].height = 10
        self._add_headers(ws, num_columns, num_rows)
        self._add_data(ws, num_columns, num_rows)
        self._add_grand_total(ws, num_columns, num_rows)
        self._add_statistics(ws, num_columns, num_rows)

        wb.save(filename)
        return filename

    def _add_title(self, ws, num_columns: int) -> None:
        """Add title row with clean design."""
        ws.merge_cells(f"A1:{chr(64 + num_columns)}1")
        ws["A1"] = "Savings Plan"
        ws["A1"].font = self.TITLE_FONT
        ws["A1"].fill = self.TITLE_FILL
        ws["A1"].alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 35

    def _add_target(self, ws, num_columns: int) -> None:
        """Add target amount row."""
        ws.merge_cells(f"A2:{chr(64 + num_columns)}2")
        ws["A2"] = f"${self.target:,} in {self.days} days"
        ws["A2"].font = self.SUBTITLE_FONT
        ws["A2"].fill = self.TITLE_FILL
        ws["A2"].alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[2].height = 25

    def _add_headers(self, ws, num_columns: int, num_rows: int) -> None:
        """Add column headers with minimal design."""
        header_row = 4
        for col in range(1, num_columns + 1):
            cell = ws.cell(row=header_row, column=col)
            day_start = (col - 1) * num_rows + 1
            day_end = min(col * num_rows, self.days)
            cell.value = f"Days {day_start}-{day_end}"
            cell.font = self.HEADER_FONT
            cell.fill = self.HEADER_FILL
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = self.CELL_BORDER

    def _add_data(self, ws, num_columns: int, num_rows: int) -> None:
        """Add daily amounts data with clean styling."""
        idx = 0
        start_row = 5
        data_font = Font(size=11, color="000000", name="SF Pro Display")

        for row in range(start_row, start_row + num_rows):
            for col in range(1, num_columns + 1):
                if idx < len(self.plan):
                    cell = ws.cell(row=row, column=col)
                    cell.value = self.plan[idx]
                    cell.number_format = "$#,##0"
                    cell.font = data_font
                    cell.alignment = Alignment(horizontal="right", vertical="center")
                    cell.border = self.CELL_BORDER

                    if row % 2 == 0:
                        cell.fill = self.ALTERNATING_FILL

                    idx += 1

    def _add_grand_total(self, ws, num_columns: int, num_rows: int) -> None:
        """Add grand total row with accent color."""
        start_row = 5
        grand_total_row = start_row + num_rows + 1

        ws.merge_cells(
            f"A{grand_total_row}:{chr(64 + num_columns - 1)}{grand_total_row}"
        )
        ws[f"A{grand_total_row}"] = "Total Savings"
        ws[f"A{grand_total_row}"].font = self.GRAND_TOTAL_FONT
        ws[f"A{grand_total_row}"].fill = self.GRAND_TOTAL_FILL
        ws[f"A{grand_total_row}"].alignment = Alignment(horizontal="right")

        last_col = chr(64 + num_columns)
        ws[f"{last_col}{grand_total_row}"].value = sum(self.plan)
        ws[f"{last_col}{grand_total_row}"].number_format = "$#,##0"
        ws[f"{last_col}{grand_total_row}"].font = self.GRAND_TOTAL_FONT
        ws[f"{last_col}{grand_total_row}"].fill = self.GRAND_TOTAL_FILL
        ws[f"{last_col}{grand_total_row}"].alignment = Alignment(horizontal="right")
        ws[f"{last_col}{grand_total_row}"].border = self.CELL_BORDER

        ws.row_dimensions[grand_total_row].height = 28

    def _add_statistics(self, ws, num_columns: int, num_rows: int) -> None:
        """Add distribution statistics with clean design."""
        start_row = 5
        stats_row = start_row + num_rows + 3

        ws.merge_cells(f"A{stats_row}:{chr(64 + num_columns)}{stats_row}")
        ws[f"A{stats_row}"] = "Distribution"
        ws[f"A{stats_row}"].font = self.STATS_HEADER_FONT
        ws[f"A{stats_row}"].fill = self.STATS_HEADER_FILL
        ws[f"A{stats_row}"].alignment = Alignment(horizontal="center")

        current_row = stats_row + 1
        headers = ["Amount", "Days", "Percentage", "Subtotal"]
        for i, header in enumerate(headers, 1):
            ws.cell(row=current_row, column=i).value = header
            ws.cell(row=current_row, column=i).font = Font(
                bold=True, size=10, color="000000", name="SF Pro Display"
            )
            ws.cell(row=current_row, column=i).fill = self.STATS_FILL
            ws.cell(row=current_row, column=i).border = self.CELL_BORDER

        current_row += 1
        stats_font = Font(size=10, color="000000", name="SF Pro Display")
        for amount in sorted(self.amounts, reverse=True):
            if amount in self.counter:
                ws.cell(row=current_row, column=1).value = f"${amount:,}"
                ws.cell(row=current_row, column=1).font = stats_font
                ws.cell(row=current_row, column=2).value = self.counter[amount]
                ws.cell(row=current_row, column=2).font = stats_font
                pct = (self.counter[amount] / self.days) * 100
                ws.cell(row=current_row, column=3).value = f"{pct:.1f}%"
                ws.cell(row=current_row, column=3).font = stats_font
                ws.cell(row=current_row, column=4).value = (
                    f"${amount * self.counter[amount]:,}"
                )
                ws.cell(row=current_row, column=4).font = stats_font

                for col in range(1, 5):
                    ws.cell(row=current_row, column=col).border = self.CELL_BORDER
                    if current_row % 2 == 0:
                        ws.cell(row=current_row, column=col).fill = (
                            self.ALTERNATING_FILL
                        )

                current_row += 1
