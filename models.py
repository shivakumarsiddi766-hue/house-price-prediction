import pandas as pd
data = {
    'area': [1000, 1500, 1800, 2400, 3000, 3500, 4000, 4500],
    'bedrooms': [2, 3, 3, 4, 4, 5, 5, 6],
    'age': [10, 5, 8, 3, 2, 1, 1, 0],
    'price': [50, 65, 70, 90, 110, 130, 150, 170]  # in lakhs
}

df = pd.DataFrame(data)


x = df[["area","bedrooms","age"]]
y = df["price"]

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(x,y)

y_pred = model.predict(x)

from sklearn.metrics import r2_score
acc = r2_score(y,y_pred)
print("r2 score:", acc)

pred = model.predict([[1900,3,6]])
print("predicted data:", pred, "lakhs")