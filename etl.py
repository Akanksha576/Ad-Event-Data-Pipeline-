import pandas as pd

df = pd.read_csv("data.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

clicks = df[df["event_type"] == "click"]
summary = clicks.groupby("ad_id")["amount"].sum().reset_index()

summary.to_csv("output.csv", index=False)

print("ETL completed. Output saved to output.csv")

# Additional analytics
event_counts = df["event_type"].value_counts().reset_index()
event_counts.columns = ["event_type", "count"]
event_counts.to_csv("event_summary.csv", index=False)

print("Event summary saved")
