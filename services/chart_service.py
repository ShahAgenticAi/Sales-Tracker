import matplotlib

# Fix threading issue
matplotlib.use('Agg')

import matplotlib.pyplot as plt

from models.sale_model import Sale

def generate_sales_chart():

    sales = Sale.query.all()

    dates = [sale.date.strftime("%d-%m") for sale in sales]

    totals = [sale.total for sale in sales]

    plt.figure(figsize=(10,5))

    plt.plot(dates, totals, marker='o')

    plt.title("Sales Overview")

    plt.xlabel("Date")

    plt.ylabel("Revenue")

    plt.xticks(rotation=45)

    plt.tight_layout()

    chart_path = "static/charts/sales_chart.png"

    plt.savefig(chart_path)

    plt.close()

    return chart_path