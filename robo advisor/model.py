from sklearn.ensemble import RandomForestClassifier
import numpy as np

def train_model():
    X = []
    y = []

    data = [
        [50000, 30000, 20000],
        [40000, 35000, 5000],
        [60000, 20000, 30000],
        [30000, 28000, 2000],
        [70000, 40000, 30000]
    ]

    for income, expense, savings in data:
        spending_ratio = expense / income
        savings_ratio = savings / income

        X.append([income, expense, savings, spending_ratio, savings_ratio])

        if savings_ratio > 0.3:
            y.append(2)  # Good
        elif savings_ratio > 0.1:
            y.append(1)  # Average
        else:
            y.append(0)  # Poor

    model = RandomForestClassifier()
    model.fit(X, y)

    return model