import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("16325569497737558.csv")

x = df.drop("output", axis=1)
y = df["output"]

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()

x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

model = LogisticRegression(max_iter=1000)

model.fit(x_train,y_train)


y_pred = model.predict(x_test)

accuracy = accuracy_score(y_test,y_pred)

print("accuracy:",accuracy)
print("\nClassification Report:\n")
print(classification_report(y_test,y_pred))

