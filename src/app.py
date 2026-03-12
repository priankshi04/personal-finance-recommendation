from recommend import get_recommendations

income = float(input("Enter monthly income: "))
rent = float(input("Enter rent expense: "))
food = float(input("Enter food expense: "))
transport = float(input("Enter transport expense: "))
bills = float(input("Enter bills expense: "))
shopping = float(input("Enter shopping expense: "))
entertainment = float(input("Enter entertainment expense: "))
savings = float(input("Enter monthly savings: "))

data = [income, rent, food, transport, bills, shopping, entertainment, savings]

category, recommendations = get_recommendations(data)

print("\nPredicted Financial Category:", category)
print("\nRecommendations:")
for rec in recommendations:
    print("-", rec)