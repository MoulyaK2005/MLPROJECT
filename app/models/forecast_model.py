from sklearn.linear_model import LinearRegression
import numpy as np
def forecast(df):
    X = np.arange(len(df)).reshape(-1,1)
    y = df["engagement"]
    model = LinearRegression()
    model.fit(X,y)
    future = np.arange(
        len(df),
        len(df)+15
    ).reshape(-1,1)
    pred = model.predict(future)
    return pred.tolist()