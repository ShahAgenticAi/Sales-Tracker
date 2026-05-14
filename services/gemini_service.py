import google.generativeai as genai

# =========================
# GEMINI API
# =========================

genai.configure(
    api_key="AIzaSyDmqxr5CSlG0JiUfJFUJf-xlXeW4UGuQmU"
)

model = genai.GenerativeModel("gemini-2.5-flash")

# =========================
# GENERATE CLEAN REPORT
# =========================

def generate_sales_summary(data):

    prompt = f"""
    You are a professional business analyst.

    Analyze the following sales data:

    {data}

    IMPORTANT RULES:

    - Do NOT use markdown
    - Do NOT use **
    - Do NOT use tables
    - Do NOT use bullet symbols like *
    - Write clean professional paragraphs
    - Use simple headings only
    - Make report organized and readable
    - Keep formatting business professional

    Generate:

    1. Executive Summary
    2. Daily Sales Summary
    3. Best Selling Products
    4. Sales Insights
    5. Business Recommendations
    """

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"AI Error: {str(e)}"