from flask import Blueprint, render_template, request, redirect

from models.sale_model import db, Sale

from datetime import datetime

sales_bp = Blueprint("sales", __name__)

# =========================
# HOME PAGE
# =========================

@sales_bp.route("/")
def home():

    sales = Sale.query.order_by(Sale.date.desc()).all()

    return render_template(
        "index.html",
        sales=sales
    )

# =========================
# ADD SALE
# =========================

@sales_bp.route("/add", methods=["GET", "POST"])
def add_sale():

    if request.method == "POST":

        product = request.form["product"]

        quantity = int(request.form["quantity"])

        price = float(request.form["price"])

        date = request.form["date"]

        total = quantity * price

        new_sale = Sale(
            product_name=product,
            quantity=quantity,
            price=price,
            total=total,
            date=datetime.strptime(date, "%Y-%m-%d")
        )

        db.session.add(new_sale)

        db.session.commit()

        return redirect("/")

    return render_template("add_sale.html")

# =========================
# EDIT SALE
# =========================

@sales_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_sale(id):

    sale = Sale.query.get_or_404(id)

    if request.method == "POST":

        sale.product_name = request.form["product"]

        sale.quantity = int(request.form["quantity"])

        sale.price = float(request.form["price"])

        sale.date = datetime.strptime(
            request.form["date"],
            "%Y-%m-%d"
        )

        sale.total = sale.quantity * sale.price

        db.session.commit()

        return redirect("/")

    return render_template(
        "edit_sale.html",
        sale=sale
    )

# =========================
# DELETE SALE
# =========================

@sales_bp.route("/delete/<int:id>")
def delete_sale(id):

    sale = Sale.query.get_or_404(id)

    db.session.delete(sale)

    db.session.commit()

    return redirect("/")