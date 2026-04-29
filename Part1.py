import pandas as pd
...
... # Load file
... df = pd.read_csv(r"C:\Users\thisi\Downloads\SP500.min.2023Jan.bars.csv")
...
... # Filter SCHW only
... schw = df[df["ticker"] == "SCHW"]
...
... # Convert correct timestamp column
... schw["timestamp"] = pd.to_datetime(schw["Unnamed: 0"], utc=True)
...
>>>
>>>
>>>
>>> daily_close = schw.groupby(schw["timestamp"].dt.date)["close"].last()
>>> out_path = r"C:\Users\thisi\Downloads\SCHW_.txt"
>>> daily_close.to_csv(out_path, index=False, header=False)
>>> print("Saved to:", out_path)
Saved to: C:\Users\thisi\Downloads\SCHW_.txt
>>> print(daily_close.head()
