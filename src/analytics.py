def calculate_kpis(df):

    total_emails = len(df)

    unique_senders = df["sender"].nunique()

    replies = df["is_reply"].sum()

    reply_rate = (
        round((replies / total_emails) * 100, 1)
        if total_emails > 0
        else 0
    )

    bussiest_hour = (
        int(df["hour"].mode()[0])
        if not df.empty
        else None
    )

    return {
        "total_emails": total_emails,
        "unique_senders": unique_senders,
        "replies": int(replies),
        "reply_rate": reply_rate,
        "bussiest_hour": bussiest_hour,
    }