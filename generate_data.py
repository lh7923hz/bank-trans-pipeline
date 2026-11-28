import random
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker 

fake = Faker()

Faker.seed(42)
random.seed(42)
            
NUM_CUSTOMERS = 1000
NUM_TRANSACTIONS = 100_000

CATEGORIES = ["groceries", "dining", "travel", "utilities", "shopping", "entertainment", "health"]

customers = [
    {"customer_id": i, "name": fake.name(), "city": fake.city()}
    for i in range (1, NUM_CUSTOMERS + 1)
]

customers_df = pd.DataFrame(customers)


start = datetime(2025, 1, 1)
transactions = []

for i in range(1, NUM_TRANSACTIONS + 1):
    transactions.append({
        "transaction_id" : i,
        "customer_id" : random.randint(1, NUM_CUSTOMERS),
        "date" : start + timedelta(days=random.randint(0, 364)),
        "category" : random.choice(CATEGORIES),
        "amount" : round(random.uniform (2, 500), 2) 
    })

transactions_df = pd.DataFrame(transactions)

customers_df.to_csv("customers.csv", index=False)
transactions_df.to_csv("transactions.csv", index=False)

print(f"Saved {len(customers_df)} customers and {len(transactions_df)} transactions")
print(transactions_df.head())