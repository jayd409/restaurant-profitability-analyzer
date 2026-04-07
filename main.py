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

daily_revenue = sales_df.groupby('date')['revenue'].sum().mean()
top_item = profit_df.iloc[0]['item_id'] if len(profit_df) > 0 else 'N/A'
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
    ('Top Item', top_item),
    ('Avg Margin', f"{margin:.1f}%"),
]

save_html(charts, 'Restaurant Profitability Analysis', kpis, 'outputs/restaurant_dashboard.html')

print(f"Avg Daily Revenue: ${daily_revenue:.0f} | Top item: {top_item} | Avg margin: {margin:.1f}%")
