import pandas as pd
import numpy as np

def item_profitability(sales_df, menu_df):
    """Calculate profit margin and metrics per menu item."""
    result = sales_df.merge(menu_df, on='item_id')
    result['profit'] = (result['selling_price'] - result['cost_price']) * result['qty_sold']
    result['margin_pct'] = ((result['selling_price'] - result['cost_price']) / result['selling_price'] * 100).round(2)

    by_item = result.groupby('item_id').agg({
        'qty_sold': 'sum',
        'revenue': 'sum',
        'profit': 'sum',
        'margin_pct': 'first',
        'category': 'first',
        'name': 'first'
    }).reset_index()

    return by_item.sort_values('profit', ascending=False)

def top_items_by_metric(profit_df, metric='revenue', n=10):
    """Get top N items by specified metric."""
    return profit_df.nlargest(n, metric)

def day_of_week_analysis(sales_df):
    """Revenue and qty patterns by day of week."""
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    by_day = sales_df.groupby('day_of_week').agg({
        'revenue': 'sum',
        'qty_sold': 'sum'
    }).reindex(days_order)
    return by_day

def monthly_trend(sales_df):
    """Monthly revenue trend."""
    df_copy = sales_df.copy()
    df_copy['date'] = pd.to_datetime(df_copy['date'])
    df_copy['month'] = df_copy['date'].dt.to_period('M').astype(str)
    monthly = df_copy.groupby('month')['revenue'].sum()
    return monthly

def category_revenue(sales_df, menu_df):
    """Revenue share by category."""
    merged = sales_df.merge(menu_df, on='item_id')
    return merged.groupby('category')['revenue'].sum()

def avg_margin(profit_df):
    """Average profit margin across all items."""
    return (profit_df['profit'].sum() / profit_df['revenue'].sum() * 100).round(2)
