import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def create_fake_data(num_rows=5000):
    np.random.seed(42)
    random.seed(42)
    
    products = {
        'Laptop': 800.0,
        'Smartphone': 600.0,
        'Headphones': 150.0,
        'Smartwatch': 200.0,
        'Tablet': 400.0,
        'Monitor': 300.0,
        'Keyboard': 50.0,
        'Mouse': 30.0
    }
    
    cities = ['Bengaluru', 'Mumbai', 'Delhi', 'Chennai', 'Hyderabad']
    channels = ['Offline', 'Online']
    
    data = []
    
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_rows):
        order_id = f"ORD{10000 + i}"
        
        # Add some duplicates
        if i % 100 == 0 and i > 0:
            order_id = f"ORD{10000 + i - 1}"
            
        product = random.choice(list(products.keys()))
        
        # Add some NULLs
        if i % 50 == 0:
            quantity = np.nan
        else:
            quantity = random.randint(1, 5)
            
        if i % 75 == 0:
            price = np.nan
        else:
            price = products[product]
            
        # Introduce some date formatting issues
        delta = timedelta(days=random.randint(0, 364), hours=random.randint(0, 23), minutes=random.randint(0, 59))
        dt = start_date + delta
        
        if i % 80 == 0:
            date_time_str = dt.strftime("%d-%m-%Y %H:%M:%S")
        else:
            date_time_str = dt.strftime("%Y-%m-%d %H:%M:%S")
            
        location = random.choice(cities)
        if i % 120 == 0:
            location = np.nan
            
        channel = random.choices(channels, weights=[0.4, 0.6])[0]
        
        data.append({
            'order_id': order_id,
            'product': product,
            'quantity': quantity,
            'price': price,
            'date_time': date_time_str,
            'store_location': location,
            'sales_channel': channel
        })
        
    df = pd.DataFrame(data)
    
    # ensure directories exist
    os.makedirs('data/raw', exist_ok=True)
    df.to_csv('data/raw/retail_sales_raw.csv', index=False)
    print("Raw dataset generated at data/raw/retail_sales_raw.csv")

if __name__ == '__main__':
    create_fake_data()
