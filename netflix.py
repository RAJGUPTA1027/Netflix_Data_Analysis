# import pandas as pd
# import matplotlib.pyplot as plt

# # load the data
# df = pd.read_csv(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\netflix_titles.csv")

# # clean data
# df = df.dropna(subset=['type','release_year','rating','country','duration'])

# # Bar chart: Movies vs TV Shows
# type_counts = df['type'].value_counts()
# plt.figure(figsize=(6,4))
# plt.bar(type_counts.index, type_counts.values, color=['skyblue','orange'])
# plt.title('Number of Movies VS TV Shows on Netflix')
# plt.xlabel('Type')
# plt.ylabel('Count')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\movies_vs_tvshows.png")
# plt.show()

# # Pie chart: Ratings
# rating_counts = df['rating'].value_counts()
# plt.figure(figsize=(8,6))
# plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
# plt.title('Percentage of Content Ratings')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\content_Rating_pie.png")
# plt.show()


# movie_df =df[df['type'] == 'Movie'].copy()
# movie_df['duration_int'] = movie_df['duration'].str.replace(' min','').astype(int)
# plt.figure(figsize=(8,6))
# plt.hist(movie_df['duration_int'], bins=30, color='purple', edgecolor = 'black')
# plt.title('Distribution of Movie Duration')
# plt.xlabel('Duration (Minutes)')
# plt.ylabel('Number of Movies')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\movies_duration_histogram.png")
# plt.show()


# release_counts = df['release_year'].value_counts().sort_index()
# plt.figure(figsize=(10,6))
# plt.scatter(release_counts.index,release_counts.values,color='red')
# plt.title('Release Year VS Number of Shows')
# plt.xlabel('Release Year')
# plt.ylabel('Number of Shows')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\release_year_Scatter.png")
# plt.show()


# country_counts = df['country'].value_counts().head(10)
# plt.figure(figsize=(8,6))
# plt.barh(country_counts.index,country_counts.values, color = 'teal')
# plt.title('Top 10 Countries by Number of Shows')
# plt.xlabel('Number of Shows')
# plt.ylabel('Country')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\top10_countries.png")
# plt.show()




# content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)
# fig,ax = plt.subplots(1,2, figsize = (12,5))

# # first subplot:movies
# ax[0].plot(content_by_year.index, content_by_year['Movie'],color='blue')
# ax[0].set_title('Movies Released Per Year')
# ax[0].set_xlabel('Year')
# ax[0].set_ylabel('Number of Movies')

# # first subplot:TV Shows
# ax[0].set_title('TV Shows Released Per Year')
# ax[0].set_xlabel('Year')
# ax[0].set_ylabel('Number of TV Shows')
# ax[0].plot(content_by_year.index, content_by_year['TV Show'],color='orange')

# fig.suptitle('Comparision of Movies and TV Shows Release Over Year')
# plt.tight_layout()
# plt.savefig(r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\movies_tv_shows_comparision.png")
# plt.show()





import matplotlib
matplotlib.use('TkAgg')
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS
import numpy as np

# ----------- SAVE PATH -------------
SAVE_PATH = r"C:\Users\rj452\OneDrive\Desktop\PROJECTS\PROJECT 4\\"
# -----------------------------------

# Load data
df = pd.read_csv(SAVE_PATH + "netflix_titles.csv")

# Basic cleaning
df = df.dropna(subset=['type', 'rating', 'country', 'duration', 'listed_in'])

# =============================================================
# 1️⃣ BAR CHART — MOVIES VS TV SHOWS
# =============================================================
plt.figure(figsize=(6, 4))
df['type'].value_counts().plot(kind='bar', color=['skyblue', 'orange'])
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(SAVE_PATH + "01_movies_vs_tvshows.png")
plt.show()

# =============================================================
# 2️⃣ PIE CHART — CONTENT RATINGS
# =============================================================
plt.figure(figsize=(7, 6))
df['rating'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title("Content Ratings Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(SAVE_PATH + "02_ratings_pie.png")
plt.show()

# =============================================================
# 3️⃣ HISTOGRAM — MOVIE DURATION
# =============================================================
Movies = df[df['type'] == "Movie"].copy()
Movies['duration_int'] = Movies['duration'].str.replace(" min", "").astype(int)

plt.figure(figsize=(8, 5))
plt.hist(Movies['duration_int'], bins=30, color="purple", edgecolor='black')
plt.title("Distribution of Movie Durations")
plt.xlabel("Minutes")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(SAVE_PATH + "03_movie_duration.png")
plt.show()

# =============================================================
# 4️⃣ SCATTER — RELEASE TREND
# =============================================================
years = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(10, 5))
plt.scatter(years.index, years.values, color='red')
plt.plot(years.index, years.values, color='black')
plt.title("Number of Releases per Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(SAVE_PATH + "04_release_trend.png")
plt.show()

# =============================================================
# 5️⃣ TOP 10 COUNTRIES
# =============================================================
plt.figure(figsize=(8, 5))
df['country'].value_counts().head(10).plot(kind='barh', color='teal')
plt.xlabel("Number of Shows")
plt.title("Top 10 Countries by Netflix Content")
plt.tight_layout()
plt.savefig(SAVE_PATH + "05_top_countries.png")
plt.show()

# =============================================================
# 6️⃣ GENRE ANALYSIS
# =============================================================
genre_list = df['listed_in'].str.split(", ").explode()
top_genres = genre_list.value_counts().head(15)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_genres.values, y=top_genres.index, palette="viridis")
plt.title("Top 15 Genres on Netflix")
plt.xlabel("Count")
plt.tight_layout()
plt.savefig(SAVE_PATH + "06_genre_analysis.png")
plt.show()

# =============================================================
# 7️⃣ WORD CLOUD — CAST
# =============================================================
cast_text = " ".join(df['cast'].dropna().astype(str).tolist())

wc = WordCloud(width=800, height=400, background_color="black",
               stopwords=set(STOPWORDS)).generate(cast_text)

plt.figure(figsize=(12, 6))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("Cast Word Cloud")
plt.savefig(SAVE_PATH + "07_cast_wordcloud.png")
plt.show()

# =============================================================
# 8️⃣ WORD CLOUD — DIRECTORS
# =============================================================
director_text = " ".join(df['director'].dropna().astype(str).tolist())

wc2 = WordCloud(width=800, height=400, background_color="black",
                stopwords=set(STOPWORDS)).generate(director_text)

plt.figure(figsize=(12, 6))
plt.imshow(wc2, interpolation="bilinear")
plt.axis("off")
plt.title("Director Word Cloud")
plt.savefig(SAVE_PATH + "08_director_wordcloud.png")
plt.show()

# =============================================================
# 9️⃣ INDIA-SPECIFIC ANALYSIS
# =============================================================
india_df = df[df['country'].str.contains("India", na=False)]

plt.figure(figsize=(8, 5))
india_df['type'].value_counts().plot(kind='bar', color=['blue', 'green'])
plt.title("India: Movies vs TV Shows")
plt.tight_layout()
plt.savefig(SAVE_PATH + "09_india_content.png")
plt.show()

# =============================================================
# 🔟 MONTH-WISE RELEASE ANALYSIS
# =============================================================
df['date_added'] = pd.to_datetime(df['date_added'], errors="coerce")
df['month'] = df['date_added'].dt.month

plt.figure(figsize=(10, 5))
df['month'].value_counts().sort_index().plot(kind='bar', color="brown")
plt.xlabel("Month")
plt.ylabel("Releases")
plt.title("Month-wise Netflix Additions")
plt.tight_layout()
plt.savefig(SAVE_PATH + "10_monthwise_release.png")
plt.show()

# =============================================================
# 1️⃣1️⃣ HEATMAP — CORRELATION
# =============================================================
corr_df = pd.DataFrame({
    "release_year": Movies['release_year'],
    "duration": Movies['duration_int']
})

plt.figure(figsize=(5, 4))
sns.heatmap(corr_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig(SAVE_PATH + "11_correlation_heatmap.png")
plt.show()

# =============================================================
# 1️⃣2️⃣ TV SHOW SEASON COUNT ANALYSIS
# =============================================================
Shows = df[df['type'] == "TV Show"].copy()
Shows['seasons_int'] = Shows['duration'].str.replace(" Seasons", "").str.replace(" Season", "").astype(int)

plt.figure(figsize=(8, 5))
plt.hist(Shows['seasons_int'], bins=10, color="darkblue", edgecolor='white')
plt.title("Distribution of TV Show Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(SAVE_PATH + "12_tv_season_distribution.png")
plt.show()

# =============================================================
# 1️⃣3️⃣ MOVIE VS TV SHOW RELEASE OVER YEARS
# =============================================================
content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)

fig, ax = plt.subplots(1, 2, figsize=(14, 5))

ax[0].plot(content_by_year.index, content_by_year['Movie'], color="blue")
ax[0].set_title("Movies Released per Year")

ax[1].plot(content_by_year.index, content_by_year['TV Show'], color="orange")
ax[1].set_title("TV Shows Released per Year")

fig.suptitle("Movies vs TV Shows Over Time")
plt.tight_layout()
plt.savefig(SAVE_PATH + "13_movies_vs_tvshows_over_years.png")
plt.show()

print("\n🎉 All analysis completed successfully! All charts saved in PROJECT 4 folder!")
