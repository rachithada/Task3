import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb

df = pd.read_csv("netflix.csv")

df['duration_num'] = df['duration'].str.extract('(\d+)')
df['duration_num'] = df['duration_num'].astype(float)



plt.figure(figsize=(13,6))

plt.subplot(1,2,1)
plt.hist(df['release_year'], bins=30)
plt.title("Distribution of release year")
plt.xlabel("year")
plt.ylabel("count")


plt.subplot(1,2,2)
plt.hist(df['duration_num'].dropna(), bins=30)
plt.title("Distribution of duration")
plt.xlabel("duration")
plt.ylabel("count")

plt.tight_layout()
plt.show()


plt.figure(figsize=(6,4))
sb.countplot(data=df, x="type")
plt.title("count of movies vs tv show")
plt.xlabel("Type")
plt.ylabel("count")
plt.show()

plt.figure(figsize=(6,4))
sb.boxplot(x=df["duration_num"])
plt.title("box plot")
plt.xlabel("duration")
plt.show()

num_df = df[['release_year', 'duration_num']]
corr_matrix = num_df.corr()
print(corr_matrix)

plt.figure(figsize=(6,4))
sb.heatmap(
    corr_matrix,
    annot=True,
    cmap='coolwarm',
    fmt=".2f"
)
plt.title("heatmap")
plt.show()