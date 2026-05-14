from flask import Blueprint, render_template
from services.chart_service import generate_sales_chart

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
def dashboard():

    chart = generate_sales_chart()

    return render_template(
        "dashboard.html",
        chart=chart
    )
