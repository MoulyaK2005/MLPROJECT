import pandas as pd
from datetime import timedelta
from app.models.forecast_model import forecast

def predict_next_15_days():

    comments = pd.read_csv("data/raw/comments.csv")

    comments["published_at"] = pd.to_datetime(comments["published_at"])

    comments["date"] = comments["published_at"].dt.date

    # Count comments per day
    trend = (
        comments.groupby("date")
        .size()
        .reset_index(name="engagement")
    )

    # Keep only last 30 days
    trend = trend.sort_values("date").tail(30)

    # Forecast next 15 days
    predictions = forecast(trend)

    # Create future dates
    last_date = trend["date"].max()

    future_dates = [
        last_date + timedelta(days=i)
        for i in range(1, 16)
    ]

    return {
        "history": {
            "dates": trend["date"].astype(str).tolist(),
            "engagement": trend["engagement"].tolist()
        },

        "forecast": {
            "dates": [str(d) for d in future_dates],
            "engagement": predictions
        }
    }