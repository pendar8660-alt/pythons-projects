import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

df = pd.read_csv("1632300362534233.csv")

df["Area"] = pd.to_numeric(df["Area"],errors="coerce")

df = df.dropna()

df = df[df["Area"] < 1000]

x = df[["Area" , "Room" , "Parking" , "Warehouse" , "Elevator" , "Address"]]
y = df["Price"]

categorical_features = ["Address"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ],
    remainder="passthrough"
)

model = Pipeline([
    ("preprocessor",preprocessor),
    ("regression", LinearRegression())
])

x_train, x_test , y_train , y_test = train_test_split(
    x,y,test_size=0.2, random_state=42
)

model.fit(x_train,y_train)

y_pred = model.predict(x_test)

mse = mean_squared_error(y_test,y_pred)
print("MSE = ",mse)

sample = pd.DataFrame({
    "Area":[120],
    "Room":[2],
    "Parking":[True],
    "Warehouse":[True],
    "Elevator":[True],
    "Address":["Shahran"]
})

price = model.predict(sample)
print("Predicted Price=", int(price[0]))
