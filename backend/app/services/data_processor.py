import pandas as pd
import io
from typing import Dict, Any

def process_sales_data(file_content: bytes, file_extension: str) -> Dict[str, Any]:
    """
    Parses sales data from bytes and computes basic insights.
    """
    try:
        if file_extension == ".csv":
            df = pd.read_csv(io.BytesIO(file_content))
        else:
            df = pd.read_excel(io.BytesIO(file_content))
        
        # Ensure column names are stripped of whitespace
        df.columns = [col.strip() for col in df.columns]

        # Validation: check if required columns exist
        required_columns = {"Revenue", "Units_Sold", "Region", "Product_Category", "Status"}
        if not required_columns.issubset(set(df.columns)):
            missing = required_columns - set(df.columns)
            raise ValueError(f"Missing required columns: {', '.join(missing)}")

        # Calculation of insights
        total_revenue = float(df["Revenue"].sum())
        total_units_sold = int(df["Units_Sold"].sum())
        
        # Grouping for top performers
        top_region = df.groupby("Region")["Revenue"].sum().idxmax()
        top_product_category = df.groupby("Product_Category")["Revenue"].sum().idxmax()
        
        cancelled_orders = int(df[df["Status"] == "Cancelled"].shape[0])

        return {
            "total_revenue": total_revenue,
            "total_units_sold": total_units_sold,
            "top_region": top_region,
            "top_product_category": top_product_category,
            "cancelled_orders": cancelled_orders
        }
    except Exception as e:
        raise ValueError(f"Error processing sales data: {str(e)}")
