from data import generate_menu, generate_sales
from forecast import item_forecast
from analysis import item_profitability, avg_margin, day_of_week_analysis
from charts import (daily_revenue_trend, top_items_chart, margin_vs_volume,
                    day_of_week_chart, category_share, forecast_top_items)
from utils import save_html

menu_df = generate_menu()
sales_df = generate_sales(menu_df, days=730)

profit_df = item_profitability(sales_df, menu_df)

forecast_df = item_forecast(sales_df, weeks_ahead=4)
forecast_df = forecast_df.merge(menu_df[['item_id', 'name']], on='item_id', how='left')

daily_revenue = sales_df.groupby('date')['revenue'].sum().mean()
top_item = profit_df.iloc[0]['name'] if len(profit_df) > 0 else 'N/A'
margin = avg_margin(profit_df)

charts = [
    ('Daily Revenue Trend', daily_revenue_trend(sales_df)),
    ('Top 10 Items by Revenue', top_items_chart(profit_df)),
    ('Margin vs Volume', margin_vs_volume(profit_df)),
    ('Revenue by Day of Week', day_of_week_chart(sales_df)),
    ('Category Revenue Share', category_share(sales_df, menu_df)),
    ('4-Week Demand Forecast', forecast_top_items(forecast_df))
]

kpis = [
    ('Avg Daily Revenue', f"${daily_revenue:.0f}"),
    ('Most Profitable Item', top_item),
    ('Avg Margin After Food Cost', f"{margin:.1f}%"),
    ('Menu Items', f"{len(menu_df)}"),
]

save_html(charts, 'Restaurant Profitability Analysis', kpis, 'outputs/restaurant_dashboard.html')

print(f"Restaurant Profitability — {len(menu_df)} menu items, {sales_df['date'].nunique()} days of sales")
print(f"Avg daily revenue: ${daily_revenue:,.0f} | Most profitable item: {top_item} | "
      f"Avg margin after food cost: {margin:.1f}%")

print("\nTop 5 items by total profit:")
print(profit_df.head(5)[['name', 'category', 'qty_sold', 'revenue', 'profit', 'margin_pct']]
      .round(0).to_string(index=False))

cat = profit_df.groupby('category').agg(revenue=('revenue', 'sum'), profit=('profit', 'sum'))
cat['margin_pct'] = (cat['profit'] / cat['revenue'] * 100).round(1)
print("\nRevenue and margin by category:")
print(cat.sort_values('revenue', ascending=False).round(0).to_string())

dow = sales_df.groupby('day_of_week')['revenue'].sum()
days = sales_df.groupby('day_of_week')['date'].nunique()
per_day = (dow / days).reindex(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
print("\nAverage revenue per day of week:")
print(per_day.round(0).to_string())
