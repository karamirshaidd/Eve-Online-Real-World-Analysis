import pandas as pd
import numpy as np
data = pd.read_csv("economy_indices_details.csv")
data["history_date"] = pd.to_datetime(data["history_date"])
def IMP(series):
    pctCNG = (series.pct_change().clip(-5, 5).abs())
    zscore = abs((series - series.mean())/series.std())
    return (pctCNG * 100 + zscore * 10)
allEV = []
groups = data.groupby(["primary_index", "sub_index"])
for (primary, sub), frame in groups:
    frame = frame.sort_values("history_date")
    if len(frame) < 12:
        continue
    frame["ValScore"] = (IMP(frame["total_value"]))
    frame["PriScore"] = (IMP(frame["price_change"]))
    frame["WeightScore"] = (IMP(frame["price_change_weighted"]))
    frame["importance"] = (frame["ValScore"] + frame["PriScore"] + frame["WeightScore"])
    top10 = (frame.sort_values("importance", ascending = False).head(10))
    print("\n")
    print("=" * 60)
    print(primary)
    print(sub)
    print()
    print(top10[["history_date", "total_value", "importance"]])
    for _, row in top10.iterrows():
        allEV.append({"primary_index": primary, "sub_index": sub, "history_date": row["history_date"], "total_value": row["total_value"], "importance": row["importance"]})
events = pd.DataFrame(allEV)
events = events.sort_values("importance", ascending=False)
print("\n")
print("=" * 80)
print("TOP 100 EVENTS IN EVE")
print("=" * 80)
print(events.head(100))
events.to_csv("important_events.csv", index=False)
print("\nSaved to important_events.csv")

events = pd.read_csv("important_events.csv")
events["history_date"] = pd.to_datetime(events["history_date"])
dateSummary = (events.groupby("history_date").agg(EventCount = ("history_date", "count"), CategoryCount = ("sub_index","nunique"), TotalImportance = ("importance", "sum"), AvgImportance = ("importance", "mean")).reset_index())
dateSummary = dateSummary.sort_values("TotalImportance", ascending=False)
print(dateSummary.head(50))

#Notes    2020-02 EVc = 7   Check 2020 Q2      2021-04      2021-11 EVc = 5     2022 02   03    04   important        2003-12     2004-12   2005-01     2006-01       2007-01       2017-11             2018-10