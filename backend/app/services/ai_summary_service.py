from groq import Groq
import os
from typing import Dict, Any
from app.core.config import settings

def generate_sales_summary(insights: Dict[str, Any]) -> str:
    """
    Takes sales insights and generates a professional summary using Groq's Llama3 model.
    """
    if not settings.GROQ_API_KEY:
        return "AI Summary unavailable: GROQ_API_KEY not configured."

    client = Groq(api_key=settings.GROQ_API_KEY)
    
    prompt = f"""
    You are a professional business analyst. Provide a concise, executive-level sales summary based on the following data:
    
    Data Insights:
    - Total Revenue: ${insights['total_revenue']:,.2f}
    - Total Units Sold: {insights['total_units_sold']}
    - Top Performing Region: {insights['top_region']}
    - Top Product Category: {insights['top_product_category']}
    - Cancelled Orders: {insights['cancelled_orders']}
    
    The summary must include:
    1. Overall revenue performance.
    2. Best performing region and product category.
    3. Mention of any cancelled orders.
    4. Strategic business recommendations.
    
    Keep the tone professional and the length to a short paragraph.
    """

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a professional sales analyst providing executive summaries."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=300,
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating AI summary: {str(e)}"
