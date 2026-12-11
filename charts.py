import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from analysis import top_items_by_metric, day_of_week_analysis, category_revenue, avg_margin

def daily_revenue_trend(sales_df):
    """Chart 1: Daily revenue trend with 7-day rolling average."""
    df_copy = sales_df.copy()
    df_copy['date'] = pd.to_datetime(df_copy['date'])
    daily = df_copy.groupby('date')['revenue'].sum()
    rolling_avg = daily.rolling(window=7).mean()

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(daily.index, daily.values, alpha=0.3, color='blue', label='Daily')
    ax.plot(rolling_avg.index, rolling_avg.values, color='darkblue', linewidth=2, label='7-day avg')
    ax.set_title('Daily Revenue Trend', fontsize=12, fontweight='bold')
    ax.set_xlabel('Date')
    ax.set_ylabel('Revenue ($)')
    ax.legend()
    return fig

def top_items_chart(profit_df):
    """Chart 2: Top 10 items by revenue."""
    top_10 = top_items_by_metric(profit_df, 'revenue', 10)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh(top_10['name'], top_10['revenue'], color='steelblue')
    ax.set_title('Top 10 Items by Revenue', fontsize=12, fontweight='bold')
    ax.set_xlabel('Revenue ($)')
    return fig

def margin_vs_volume(profit_df):
    """Chart 3: Margin vs volume scatter (colored by category)."""
    color_map = {'Appetizer': 'green', 'Entree': 'blue', 'Dessert': 'orange', 'Drink': 'red'}
    colors = [color_map.get(c, 'gray') for c in profit_df['category']]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(profit_df['qty_sold'], profit_df['margin_pct'], s=100, c=colors, alpha=0.6)
    ax.set_title('Margin vs Volume by Item', fontsize=12, fontweight='bold')
    ax.set_xlabel('Units Sold')
    ax.set_ylabel('Profit Margin (%)')

    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor=color, label=cat) for cat, color in color_map.items()]
    ax.legend(handles=legend_elements, loc='best')
    return fig

def day_of_week_chart(sales_df):
    """Chart 4: Revenue by day of week."""
    by_day = day_of_week_analysis(sales_df)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(range(len(by_day)), by_day['revenue'].values, color='teal')
    ax.set_xticks(range(len(by_day)))
    ax.set_xticklabels(by_day.index, rotation=45)
    ax.set_title('Revenue by Day of Week', fontsize=12, fontweight='bold')
    ax.set_ylabel('Revenue ($)')
    return fig

def category_share(sales_df, menu_df):
    """Chart 5: Category revenue share."""
    cat_rev = category_revenue(sales_df, menu_df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.pie(cat_rev.values, labels=cat_rev.index, autopct='%1.1f%%')
    ax.set_title('Revenue Share by Category', fontsize=12, fontweight='bold')
    return fig

def forecast_top_items(forecast_df):
    """Chart 6: 4-week demand forecast (top 5 items)."""
    top_5 = forecast_df.nlargest(5, 'forecast_qty_4wk')
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(top_5['name'], top_5['forecast_qty_4wk'], color='coral')
    ax.tick_params(axis='x', rotation=20)
    ax.set_title('4-Week Demand Forecast (Top 5 Items)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Forecast Qty')
    ax.tick_params(axis='x', rotation=45)
    return fig
