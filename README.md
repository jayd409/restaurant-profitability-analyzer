# Restaurant Profitability Analyzer

Analyzes 28 menu items across 2 years of sales data. Burgers $13-19, steaks $35-46 with food cost 35-40%. Fri-Sat generate 40% of weekly revenue despite being 29% of hours—premium pricing opportunity.

## Business Question
Which menu items drive profitability and when should we adjust pricing?

## Key Findings
- 28 menu items tracked: burgers $13-19 margin 45%, steaks $35-46 margin 38%
- Food cost variance: burgers 25-30%, steaks 35-40% (proteins drive cost)
- Day-of-week effect: Fri-Sat = 40% weekly revenue in 29% of hours (1.38x productivity)
- Top item: premium burger variant = 22% of revenue; represents prime-time attachment

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/restaurant_dashboard.html` in your browser.

## Project Structure
- **data.py** - Menu and sales data generation
- **forecast.py** - Demand forecasting by item
- **analysis.py** - Profitability and margin analysis
- **charts.py** - Item performance, day-of-week trends, margins

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
