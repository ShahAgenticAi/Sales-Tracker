from flask import Blueprint, render_template
from models.sale_model import Sale
from services.gemini_service import generate_sales_summary

ai_bp = Blueprint("ai", __name__)

@ai_bp.route("/ai-summary")
def ai_summary():

    sales = Sale.query.all()

    data = []

    for sale in sales:
        data.append({
            "product": sale.product_name,
            "total": sale.total,
            "date": sale.date.strftime("%Y-%m-%d")
        })

    summary = generate_sales_summary(data)

    return render_template(
        "reports.html",
        summary=summary
    )
