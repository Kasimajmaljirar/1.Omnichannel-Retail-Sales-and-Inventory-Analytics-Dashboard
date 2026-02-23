import pandas as pd
import numpy as np
import os

def clean_data(input_path='data/raw/retail_sales_raw.csv', output_path='data/processed/retail_sales_cleaned.csv'):
    print(f"Loading raw data from {input_path}...")
    df = pd.read_csv(input_path)
    
    print(f"Initial shape: {df.shape}")
    
    # 1. Remove duplicate records
    df = df.drop_duplicates()
    print(f"Shape after removing duplicates: {df.shape}")
    
    # 2. Handle NULL values
    # For numeric columns like quantity and price, we could impute with median or mode, but let's drop rows with completely missing essential info for accuracy
    # Alternatively, we could fill quantity with 1 if missing, and price with mode per product.
    
    # Fill missing quantity with median quantity (1)
    df['quantity'] = df['quantity'].fillna(df['quantity'].median())
    
    # Fill missing price using the mean price of the corresponding product
    df['price'] = df.groupby('product')['price'].transform(lambda x: x.fillna(x.mean()))
    
    # Fill missing store locations with 'Unknown'
    df['store_location'] = df['store_location'].fillna('Unknown')
    
    # 3. Standardize date/time format
    # The dataset has mixed formats. pd.to_datetime with format='mixed' handles this in pandas >= 2.0
    try:
        df['date_time'] = pd.to_datetime(df['date_time'], format='mixed', dayfirst=True)
    except:
        # Fallback for older pandas versions
        df['date_time'] = pd.to_datetime(df['date_time'], errors='coerce')
        
    print(f"Nulls after dates standardization: \n{df.isnull().sum()}")
    
    # 4. Validate data types
    df['quantity'] = df['quantity'].astype(int)
    df['price'] = df['price'].astype(float)
    
    # Calculate Total Sales revenue per row
    df['total_sales'] = df['quantity'] * df['price']
    
    # Add time-based columns for easy dashboarding/aggregation later
    df['day_of_week'] = df['date_time'].dt.day_name()
    df['hour_of_day'] = df['date_time'].dt.hour
    df['month'] = df['date_time'].dt.month_name()
    df['year'] = df['date_time'].dt.year
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned dataset saved to {output_path}")

if __name__ == '__main__':
    clean_data()
