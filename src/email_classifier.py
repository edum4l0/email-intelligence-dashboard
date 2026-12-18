def classify_email(subject):

    if not isinstance(subject, str):
        return "Other"

    subject = subject.lower()

    categories = {
        "Billing": [
            "invoice",
            "billing",
            "payment",
            "adjustment",
        ],
        "Pricing": [
            "pricing",
            "quotation",
            "discount",
            "rate",
        ],
        "Technical Support": [
            "technical",
            "support",
            "incident",
            "ticket",
        ],
        "Operations": [
            "activation",
            "service",
            "operations",
        ],
        "Reporting": [
            "report",
            "dashboard",
            "analysis",
        ],
        "Account Management": [
            "account",
            "contract",
            "customer",
        ],
    }

    for category, keywords in categories.items():
        if any(keyword in subject for keyword in keywords):
            return category

    return "Other"