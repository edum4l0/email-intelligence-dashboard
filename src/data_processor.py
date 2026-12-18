import pandas as pd


def process_emails(df):

    df = df.copy()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df["day"] = df["date"].dt.date
    df["hour"] = df["date"].dt.hour
    df["weekday"] = df["date"].dt.day_name()

    df["subject_length"] = df["subject"].fillna("").str.len()

    df["is_reply"] = (
        df["subject"]
        .fillna("")
        .str.upper()
        .str.startswith("RE:")
    )
    
    from src.email_classifier import classify_email

    df["category"] = df["subject"].apply(classify_email)

    return df