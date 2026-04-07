import pandas as pd
import numpy as np

PREMIUM = ['grilled', 'smoked', 'roasted', 'fresh', 'artisan', 'house', 'braised', 'charred', 'seasonal', 'signature']

def appeal_score(name):
    """Score menu item name appeal (higher is more premium)."""
    hits = sum(1 for w in PREMIUM if w in name.lower())
    wc = len(name.split())
    return round(min(10, 5 + hits*1.5 + (0.5 if wc >= 3 else 0)), 1)

def item_forecast(df, item_col='item_id', qty_col='qty_sold', date_col='date', weeks_ahead=4):
    """Forecast demand for menu items using EWMA."""
    df = df.copy()
    df['week'] = pd.to_datetime(df[date_col]).dt.to_period('W').astype(str)
    weekly = df.groupby(['week', item_col])[qty_col].sum().reset_index()
    results = []
    for item, grp in weekly.groupby(item_col):
        ts = grp.sort_values('week')[qty_col]
        if len(ts) < 4:
            continue
        ewma = ts.ewm(span=4).mean()
        last = float(ewma.iloc[-1])
        forecast_total = last * weeks_ahead
        results.append({
            'item_id': item,
            'forecast_qty_4wk': round(forecast_total, 0),
            'avg_weekly': round(last, 1)
        })
    return pd.DataFrame(results)
