# ==========================================
# Netflix Movies & TV Shows EDA Project
# ==========================================

# ==========================================
# 1. Import Libraries
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 2. Load Dataset
# ==========================================

df = pd.read_csv("netflix_dataset.csv")

# ==========================================
# 3. Data Understanding
# ==========================================

# ------------------------------------------
# 3.1 Display First 5 Rows
# ------------------------------------------
# print(df.head())

# ------------------------------------------
# 3.2 Display Last 5 Rows
# ------------------------------------------
# print(df.tail())

# ------------------------------------------
# 3.3 Check Dataset Shape
# ------------------------------------------
# print(df.shape)

# ------------------------------------------
# 3.4 Display Column Names
# ------------------------------------------
# print(df.columns)

# ------------------------------------------
# 3.5 Dataset Information
# ------------------------------------------
# print(df.info())

# ------------------------------------------
# 3.6 Summary Statistics
# ------------------------------------------
# print(df.describe())

# ------------------------------------------
# 3.7 Check Missing Values
# ------------------------------------------
# print(df.isnull().sum())

# ------------------------------------------
# 3.8 Check Duplicate Records
# ------------------------------------------
# print(df.duplicated().sum())

# ==========================================
# 4. Data Cleaning
# ==========================================

# ------------------------------------------
# 4.1 Handle Missing Values
# ------------------------------------------

df["director"] = df["director"].fillna("Unknown")

df["cast"] = df["cast"].fillna("Not Available")

df["country"] = df["country"].fillna("Unknown")

df["rating"] = df["rating"].fillna("Not Rated")

df["duration"] = df["duration"].fillna("Unknown")

# Remove rows where date_added is missing

df = df.dropna(subset=["date_added"])

# ------------------------------------------
# 4.2 Remove Duplicate Records
# ------------------------------------------

df = df.drop_duplicates()
# ------------------------------------------
# 4.3 Convert Data Types
# ------------------------------------------

# Remove leading and trailing spaces

df["date_added"] = df["date_added"].str.strip()

# Convert object to datetime

df["date_added"] = pd.to_datetime(df["date_added"])

# ------------------------------------------
# 4.4 Verify Cleaned Dataset
# ------------------------------------------

print(df.dtypes)

print(df.isnull().sum())

print(df.duplicated().sum())

# ------------------------------------------
# 4.5 Save Cleaned Dataset
# ------------------------------------------

df.to_csv("netflix_cleaned.csv", index=False)

# ==========================================
# 5. Exploratory Data Analysis (EDA)
# ==========================================

# ------------------------------------------
# 5.1 Movies vs TV Shows Distribution
# ------------------------------------------

# print(df["type"].value_counts())

# ------------------------------------------
# 5.2 Content Rating Distribution
# ------------------------------------------

# print(df["rating"].value_counts())

# ------------------------------------------
# 5.3 Top 10 Countries by Number of Titles
# ------------------------------------------

# print(df["country"].value_counts().head(10))

# ------------------------------------------
# 5.4 Release Year Distribution
# ------------------------------------------

# print(df["release_year"].value_counts().sort_index())

# ------------------------------------------
# 5.5 Year-wise Netflix Content Additions
# ------------------------------------------

# print(df["date_added"].dt.year.value_counts().sort_index())

# ------------------------------------------
# 5.6 Month-wise Netflix Content Additions
# ------------------------------------------

# print(df["date_added"].dt.month_name().value_counts())

# ------------------------------------------
# 5.7 Top 10 Directors by Number of Titles
# ------------------------------------------

# print(df[df["director"] !="Unknown"] ["director"].value_counts().head(10))

# ------------------------------------------
# 5.8 Top 10 Actors by Number of Appearances
# ------------------------------------------

# actors= df[df["cast"] != "Not Available"] ["cast"].str.split(", ").explode()
# print(actors.value_counts().head(10))

# ------------------------------------------
# 5.9 Movie Duration Distribution
# ------------------------------------------

# print(df[df["type"] == "Movie"]["duration"].value_counts().head(10))

# ------------------------------------------
# 5.10 TV Show Seasons Distribution
# ------------------------------------------

# print(df[df["type"] == "TV Show"]["duration"].value_counts().head(10))

# ==========================================
# 6. Data Visualization
# ==========================================

# ------------------------------------------
# 6.1 Movies vs TV Shows Distribution
# ------------------------------------------

# ax=df["type"].value_counts().plot(kind="bar")

# plt.title("Movies vs TV Shows")
# plt.xlabel("Content Type")
# plt.ylabel("Number of Titles")
#
# plt.xticks(rotation=0)
# ax.bar_label(ax.containers[0])

# plt.savefig("movies_vs_tvshows.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.2 Content Rating Distribution
# ------------------------------------------

# ax=df["rating"].value_counts().plot(kind="bar", figsize=(10,5))

# plt.title("Netflix Content Rating Distribution")
# plt.xlabel("Rating")
# plt.ylabel("Number of Titles")

# plt.xticks(rotation=45)
# plt.grid(axis="y")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("content_rating_distribution.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.3 Top 10 Countries by Number of Titles
# ------------------------------------------

# ax=df["country"].value_counts().head(10).plot(kind="barh",figsize=(10,5))

# plt.title("Top 10 countries by Number of Titles")
# plt.xlabel("Number of Titles")
# plt.ylabel("Country")

# plt.grid(axis="x")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("top_10_countries.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.4 Release Year Distribution
# ------------------------------------------

# df["release_year"].value_counts().sort_index().plot(kind="line",color="steelblue")

# plt.title("Netflix Content by Release Year")
# plt.xlabel("Release year")
# plt.ylabel("Number of releases")

# plt.grid()
# plt.tight_layout()

# plt.savefig("release_year_distribution.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.5 Year-wise Netflix Content Additions
# ------------------------------------------

# df["date_added"].dt.year.value_counts().sort_index().plot(kind="line", color="steelblue")

# plt.title("Year-wise Netflix Content Additions")
# plt.xlabel("Year")
# plt.ylabel("Number of Titles Added")

# plt.grid()
# plt.tight_layout()

# plt.savefig("yearwise_content_additions.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.6 Month-wise Netflix Content Additions
# ------------------------------------------

# ax=df["date_added"].dt.month_name().value_counts().plot(kind="bar", color="steelblue")

# plt.title("Month-wise Netflix Content Additions")
# plt.xlabel("Month")
# plt.ylabel("Number of Titles Added")

# plt.xticks(rotation=45)
# plt.grid(axis="y")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("monthwise_content_additions.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.7 Top 10 Directors by Number of Titles
# ------------------------------------------

# ax=(df[df["director"] !="Unknown"] ["director"].value_counts().head(10)).plot(kind="barh")

# plt.title("Top 10 Directors by number of Titles")
# plt.xlabel("Number of Titles")
# plt.ylabel("Director")

# plt.grid(axis="x")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("top_10_directors.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.8 Top 10 Actors by Number of Titles
# ------------------------------------------

# actors = df[df["cast"] != "Not Available"]["cast"].str.split(", ").explode()

# ax=actors.value_counts().head(10).plot(kind="barh", color="steelblue")

# plt.title("Top 10 Actors by Number of Titles")
# plt.xlabel("Number of Titles")
# plt.ylabel("Actor")

# plt.grid(axis="x")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("top_10_actors.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.9 Movie Duration Distribution
# ------------------------------------------

# ax=df[df["type"] == "Movie"]["duration"].value_counts().head(10).plot(kind="bar", color="steelblue")

# plt.title("Top 10 Movie Durations")
# plt.xlabel("Duration")
# plt.ylabel("Number of Movies")

# plt.xticks(rotation=45)
# plt.grid(axis="y")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("movie_duration_distribution.png", dpi=300, bbox_inches="tight")
# plt.show()

# ------------------------------------------
# 6.10 TV Show Seasons Distribution
# ------------------------------------------

# ax=df[df["type"] == "TV Show"]["duration"].value_counts().head(10).plot(kind="bar", color="steelblue")

# plt.title("Top 10 TV Show Seasons")
# plt.xlabel("Number of Seasons")
# plt.ylabel("Number of TV Shows")

# plt.xticks(rotation=45)
# plt.grid(axis="y")
# plt.tight_layout()
# ax.bar_label(ax.containers[0])

# plt.savefig("tv_show_seasons_distribution.png", dpi=300, bbox_inches="tight")
# plt.show()

# ==========================================
# 7. Key Findings
# ==========================================

# 1. Movies are more than TV Shows on Netflix.
# 2. TV-MA is the most common content rating.
# 3. United States has the highest number of titles.
# 4. Most content was released around 2018.
# 5. Netflix added the highest number of titles in 2019.
# 6. July is one of the busiest months for adding content.
# 7. Rajiv Chilaka is the director with the most titles.
# 8. Anupam Kher is among the actors with the most appearances.
# 9. Most movies are around 90–100 minutes long.
# 10. Most TV Shows have only one season.

# ==========================================
# 8. Business Insights
# ==========================================

# • Netflix focuses more on movies than TV Shows.
# • The platform mainly targets mature audiences through TV-MA content.
# • The United States is Netflix's largest content source.
# • Netflix rapidly expanded its content library between 2016 and 2019.
# • Single-season TV Shows dominate the catalogue, indicating a preference for limited series.
# • Movies with durations between 90 and 100 minutes are the most common.

# ==========================================
# 9. Project Conclusion
# ==========================================

# This project analysed the Netflix Movies and TV Shows dataset using Python,
# Pandas and Matplotlib. The dataset was cleaned by handling missing values,
# removing duplicate records and converting the 'date_added' column to datetime format.

# Exploratory Data Analysis (EDA) identified important trends in content type,
# ratings, countries, release years, content additions, directors, actors and
# durations.

# The visualisations provided meaningful insights into Netflix's content
# distribution and content trends, helping to better understand the platform's
# content strategy.
