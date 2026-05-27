def get_recommendation(pred, expense, income):
    ratio = expense / income

    if pred == 0:
        return f"⚠ High Risk: Reduce expenses by {int(ratio*10)}% and start saving."
    elif pred == 1:
        return "⚖ Medium: Try SIP investment ₹2000/month."
    else:
        return "✅ Low Risk: Invest in mutual funds & diversify portfolio."