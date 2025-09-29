# data_loader.py

import pandas as pd
from typing import Optional, Dict, Any

# Load the data from the CSV file into a pandas DataFrame
try:
    customers_df = pd.read_csv("../data/customers.csv")
    # Set customer_id as the index for faster lookups
    customers_df.set_index("customer_id", inplace=True) 
except FileNotFoundError:
    print("Error: 'customers.csv' not found. Please ensure the file is in the same directory.")
    customers_df = pd.DataFrame()

def get_customer_by_id(customer_id: int) -> Optional[Dict[str, Any]]:
    """
    Finds a customer by their ID and returns their data as a dictionary.
    """
    if customer_id in customers_df.index:
        # .to_dict() converts the row to a Python dictionary
        return customers_df.loc[customer_id].to_dict()
    return None