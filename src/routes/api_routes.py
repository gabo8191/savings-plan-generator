"""API routes for savings plan generation."""

from datetime import datetime

from flask import Blueprint, current_app, jsonify, request, send_file

from src.services.file_service import FileService
from src.services.plan_service import PlanService
from src.utils.formatters import parse_amounts_string
from src.validators import ValidationError

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/generate", methods=["POST"])
def generate_plan():
    """Generate savings plan and return Excel file."""
    try:
        # Get form data
        target = request.form.get("target", type=int)
        days = request.form.get("days", type=int)
        amounts_str = request.form.get("amounts", "")

        # Validate required fields
        if not target:
            return jsonify({"error": "Target amount is required"}), 400

        if not days:
            return jsonify({"error": "Number of days is required"}), 400

        if not amounts_str:
            return jsonify({"error": "Available amounts are required"}), 400

        # Parse amounts
        try:
            amounts = parse_amounts_string(amounts_str)
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

        # Generate plan
        plan_service = PlanService()
        result = plan_service.generate_plan(target, days, amounts)

        return jsonify(result)

    except ValidationError as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        current_app.logger.error(f"Error generating plan: {str(e)}")
        return (
            jsonify({"error": "An unexpected error occurred. Please try again."}),
            500,
        )


@api_bp.route("/download/<filename>")
def download_file(filename):
    """Download generated Excel file."""
    try:
        file_service = FileService(current_app.config["UPLOAD_FOLDER"])
        filepath = file_service.get_file_path(filename)

        if not file_service.file_exists(filename):
            return jsonify({"error": "File not found or has expired"}), 404

        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

    except Exception as e:
        current_app.logger.error(f"Error downloading file: {str(e)}")
        return jsonify({"error": "Error downloading file"}), 500


@api_bp.route("/validate", methods=["POST"])
def validate_inputs():
    """Validate inputs without generating plan."""
    try:
        data = request.get_json()

        target = data.get("target")
        days = data.get("days")
        amounts_str = data.get("amounts", "")

        if not all([target, days, amounts_str]):
            return jsonify({"valid": False, "error": "All fields are required"}), 400

        amounts = parse_amounts_string(amounts_str)

        plan_service = PlanService()
        feasibility = plan_service.validate_feasibility(target, days, amounts)

        return jsonify({"valid": True, "feasibility": feasibility})

    except ValidationError as e:
        return jsonify({"valid": False, "error": str(e)}), 400

    except Exception as e:
        return jsonify({"valid": False, "error": "Invalid input format"}), 400


@api_bp.route("/health")
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})
