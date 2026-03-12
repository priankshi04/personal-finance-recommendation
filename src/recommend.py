import pickle

with open("models/finance_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

def get_recommendations(data):
    income = data[0]
    rent = data[1]
    food = data[2]
    transport = data[3]
    bills = data[4]
    shopping = data[5]
    entertainment = data[6]
    savings = data[7]

    prediction = model.predict([data])[0]
    category = label_encoder.inverse_transform([prediction])[0]

    recommendations = []

    if savings < 0.2 * income:
        recommendations.append("Increase your savings to at least 20% of your income.")

    if shopping > 0.15 * income:
        recommendations.append("Your shopping expense is high. Try reducing non-essential purchases.")

    if food > 0.2 * income:
        recommendations.append("Your food expense is high. Consider setting a monthly food budget.")

    if rent > 0.4 * income:
        recommendations.append("Your rent is too high compared to your income.")

    if entertainment > 0.1 * income:
        recommendations.append("Try reducing entertainment expenses to improve savings.")

    if not recommendations:
        recommendations.append("Your financial spending pattern looks healthy. Keep maintaining this balance.")

    return category, recommendations