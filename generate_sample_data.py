import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

from src.data_processor import process_emails


# Reproducible synthetic data
random.seed(42)

senders = [
    "billing@example.com",
    "pricing@example.com",
    "support@example.com",
    "operations@example.com",
    "sales@example.com",
    "finance@example.com",
    "notifications@example.com",
    "customerservice@example.com",
]

subjects = [
    "Pricing request",
    "Invoice clarification",
    "Technical support request",
    "Customer account update",
    "Service activation",
    "Monthly report",
    "Billing adjustment",
    "Contract information",
]

emails = []

start_date = datetime(2026, 10, 1)

# Generate 300 fictional emails
for _ in range(300):

    date = start_date + timedelta(
        days=random.randint(0, 45),
        hours=random.randint(7, 19),
        minutes=random.randint(0, 59),
    )

    subject = random.choice(subjects)

    if random.random() < 0.40:
        subject = f"RE: {subject}"

    emails.append({
        "date": date,
        "sender": random.choice(senders),
        "subject": subject,
    })


# Convert to DataFrame
df = pd.DataFrame(emails)

# Reuse our existing transformation logic
df = process_emails(df)

# Sort chronologically
df = df.sort_values("date")

# Create public sample data directory
Path("sample_data").mkdir(exist_ok=True)

# Save synthetic dataset
df.to_csv(
    "sample_data/sample_emails.csv",
    index=False,
)

print(f"Synthetic emails generated: {len(df)}")
print("Dataset saved to sample_data/sample_emails.csv")