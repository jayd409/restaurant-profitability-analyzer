import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

def generate_menu():
    """Generate 30 realistic casual dining menu items with real pricing."""
    # Realistic menu items organized by category
    menu_data = [
        # Appetizers (8-14)
        {'name': 'Bruschetta Trio', 'category': 'Appetizer', 'cost': 2.50, 'price': 9.95},
        {'name': 'Fried Calamari', 'category': 'Appetizer', 'cost': 3.20, 'price': 11.95},
        {'name': 'Spinach Artichoke Dip', 'category': 'Appetizer', 'cost': 2.80, 'price': 10.95},
        {'name': 'Chicken Tenders', 'category': 'Appetizer', 'cost': 3.50, 'price': 12.95},

        # Burgers (12-18)
        {'name': 'Classic Cheeseburger', 'category': 'Burger', 'cost': 3.80, 'price': 13.95},
        {'name': 'Bacon Swiss Burger', 'category': 'Burger', 'cost': 4.20, 'price': 15.95},
        {'name': 'Mushroom Truffle Burger', 'category': 'Burger', 'cost': 4.80, 'price': 17.95},
        {'name': 'Double Patty Deluxe', 'category': 'Burger', 'cost': 5.50, 'price': 18.95},

        # Steaks (24-45)
        {'name': 'Ribeye 10oz', 'category': 'Steak', 'cost': 10.50, 'price': 34.95},
        {'name': 'Filet Mignon 8oz', 'category': 'Steak', 'cost': 12.00, 'price': 39.95},
        {'name': 'New York Strip 12oz', 'category': 'Steak', 'cost': 11.80, 'price': 37.95},
        {'name': 'Prime Rib 14oz', 'category': 'Steak', 'cost': 15.00, 'price': 45.95},

        # Pasta (14-22)
        {'name': 'Spaghetti Marinara', 'category': 'Pasta', 'cost': 3.50, 'price': 14.95},
        {'name': 'Fettuccine Alfredo', 'category': 'Pasta', 'cost': 4.00, 'price': 15.95},
        {'name': 'Lasagna Bolognese', 'category': 'Pasta', 'cost': 4.20, 'price': 16.95},
        {'name': 'Shrimp Scampi', 'category': 'Pasta', 'cost': 5.80, 'price': 21.95},

        # Salads (10-16)
        {'name': 'Garden Salad', 'category': 'Salad', 'cost': 2.00, 'price': 10.95},
        {'name': 'Caesar Salad', 'category': 'Salad', 'cost': 2.50, 'price': 11.95},
        {'name': 'Grilled Chicken Salad', 'category': 'Salad', 'cost': 3.50, 'price': 14.95},
        {'name': 'Salmon Salad', 'category': 'Salad', 'cost': 5.00, 'price': 16.95},

        # Pizza (14-24)
        {'name': 'Margherita Pizza', 'category': 'Pizza', 'cost': 4.50, 'price': 16.95},
        {'name': 'Pepperoni Pizza', 'category': 'Pizza', 'cost': 4.80, 'price': 17.95},
        {'name': 'Meat Lovers Pizza', 'category': 'Pizza', 'cost': 6.00, 'price': 22.95},
        {'name': 'Veggie Supreme Pizza', 'category': 'Pizza', 'cost': 5.20, 'price': 18.95},

        # Desserts (6-10)
        {'name': 'Chocolate Cake', 'category': 'Dessert', 'cost': 1.50, 'price': 7.95},
        {'name': 'Cheesecake', 'category': 'Dessert', 'cost': 1.80, 'price': 8.95},
        {'name': 'Tiramisu', 'category': 'Dessert', 'cost': 1.70, 'price': 8.95},

        # Drinks (3-8)
        {'name': 'Soft Drink', 'category': 'Drink', 'cost': 0.40, 'price': 3.50},
        {'name': 'Iced Tea', 'category': 'Drink', 'cost': 0.50, 'price': 4.50},
        {'name': 'Coffee', 'category': 'Drink', 'cost': 0.60, 'price': 5.95},
        {'name': 'Glass of Wine', 'category': 'Drink', 'cost': 2.50, 'price': 8.95},
    ]

    menu_items = []
    for i, item in enumerate(menu_data):
        menu_items.append({
            'item_id': f'ITEM{i+1:03d}',
            'name': item['name'],
            'category': item['category'],
            'cost_price': item['cost'],
            'selling_price': item['price']
        })

    return pd.DataFrame(menu_items)

def generate_sales(menu_df, days=730):
    """Generate 2 years of realistic daily sales for menu items."""
    sales = []
    start_date = datetime(2022, 1, 1)

    for day in range(days):
        date = start_date + timedelta(days=day)
        day_of_week = date.strftime('%A')
        day_num = date.weekday()  # 0=Mon, 4=Fri, 5=Sat, 6=Sun
        is_weekend = 1 if day_num >= 5 else 0
        month = date.month

        # Realistic daily covers (customer count): 80-200 weekdays, 180-320 weekends
        if is_weekend:
            daily_covers = int(np.random.uniform(180, 320))
        else:
            # Weekdays less busy Tue-Thu
            if day_num in [1, 2, 3]:  # Tue, Wed, Thu
                daily_covers = int(np.random.uniform(80, 140))
            else:  # Mon, Fri (slightly busier)
                daily_covers = int(np.random.uniform(120, 180))

        # Seasonal adjustment: summer and December busier
        seasonal_mult = 1.2 if month in [5, 6, 7, 8, 12] else 0.85

        for _, item in menu_df.iterrows():
            # Category-based demand distribution
            category = item['category']
            if category == 'Appetizer':
                # ~20-30% of covers order appetizers
                sell_through = np.random.uniform(0.15, 0.35)
            elif category == 'Burger':
                # ~15-25% order burgers
                sell_through = np.random.uniform(0.10, 0.25)
            elif category == 'Steak':
                # ~8-15% order steaks
                sell_through = np.random.uniform(0.05, 0.15)
            elif category == 'Pasta':
                # ~12-20% order pasta
                sell_through = np.random.uniform(0.08, 0.22)
            elif category == 'Salad':
                # ~10-18% order salads
                sell_through = np.random.uniform(0.08, 0.20)
            elif category == 'Pizza':
                # ~15-25% order pizza
                sell_through = np.random.uniform(0.10, 0.28)
            elif category == 'Dessert':
                # ~8-15% of covers order dessert
                sell_through = np.random.uniform(0.05, 0.18)
            else:  # Drink
                # Nearly everyone gets a drink, ~95%+
                sell_through = np.random.uniform(0.90, 1.05)

            qty = int(max(0, daily_covers * sell_through * seasonal_mult + np.random.normal(0, 1)))

            if qty > 0:
                revenue = qty * item['selling_price']
                sales.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'item_id': item['item_id'],
                    'qty_sold': qty,
                    'revenue': round(revenue, 2),
                    'day_of_week': day_of_week,
                    'is_weekend': is_weekend,
                    'month': month
                })

    return pd.DataFrame(sales)
