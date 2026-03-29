import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("youtube_data.csv")
print(df)

#create new metric
df["engagement"] = (df["likes"] + df["comments"]) / df["views"]

#basic stats for calculating average views, total videos and engagement rate
print("\n===== Basic Stats ==========")
print("Average views: ", df["views"].mean())
print("Total videos:", len(df))

print("\n======= With Engagement =========")
print(df)

#Rank videos by views
best_video = df.sort_values(by="views", ascending = False).iloc[0]
print("\n======= best video(by views) ==========")
print(best_video)

#Rank video by engagement rate
best_engagement = df.sort_values(by="engagement", ascending = False).iloc[0]
print("\n======= best video(by engagement) =========")
print(best_engagement)

#chart
plt.bar(df["title"], df["views"])
plt.title("Views per Video")
plt.xlabel("Video")
plt.ylabel("Views")
plt.show()