# Restaurant Profitability Analyzer

A busy restaurant isn't always a profitable one. This project looks at which menu items earn their place, how margins compare across the menu and which days bring in the most revenue.

**Live case study:** https://jayd409.github.io/projects/restaurant-profitability-analyzer/

## Business question
Which menu items and days drive profit, and how do margins compare across the menu?

## Approach
- Generates two years of daily sales for a casual-dining menu with item-level food costs and prices.
- Calculates revenue, profit and margin after food cost by item, category and day of week.
- Forecasts the next four weeks of demand for the top items.

## Key results
- 31 menu items over 730 days; average daily revenue $15,496.
- Glass of Wine is the most profitable item, and drinks are the most profitable category (82.0% margin after food cost).
- Steak brings in the most food revenue but has the lowest margin (69.0%).
- Saturday and Sunday average roughly twice the revenue of Tuesday to Thursday.

## Data
Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/restaurant-profitability-analyzer.git
cd restaurant-profitability-analyzer
pip install -r requirements.txt
python main.py
```

Then open `outputs/restaurant_dashboard.html` in a browser.

## Outputs
- `outputs/restaurant_dashboard.html`

## Project structure
```
.gitignore
analysis.py
charts.py
data.py
forecast.py
main.py
requirements.txt
utils.py
```

## Tech stack
Python, pandas, NumPy, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
