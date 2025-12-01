
import pandas as pd
import json
import os

DATA_DIR = "/content"

ratings_path = os.path.join(DATA_DIR, "ratings.dat")
movies_path  = os.path.join(DATA_DIR, "movies.dat")
users_path   = os.path.join(DATA_DIR, "users.dat")

# ----------------------------

# ratings.dat format: UserID::MovieID::Rating::Timestamp
rating = pd.read_csv(
    ratings_path,
    header=None,
    sep="::",
    names=["uid", "iid", "rating", "timestamp"],
    engine="python"
)

# movies.dat format: MovieID::Title::Genres
item_info = pd.read_csv(
    movies_path,
    sep="::",
    encoding="latin-1",
    engine="python",
    names=["iid", "title", "genres"]
)

# users.dat format: UserID::Gender::Age::Occupation::Zip-code
user_info = pd.read_csv(
    users_path,
    sep="::",
    encoding="latin-1",
    engine="python",
    names=["uid", "gender", "age", "occupation", "zipcode"]
)

print("Shapes:")
print("ratings:", rating.shape)
print("movies :", item_info.shape)
print("users  :", user_info.shape)

# ----------------------

movies_records = []
for _, row in item_info.iterrows():
    genres = [] if pd.isna(row["genres"]) else str(row["genres"]).split("|")
    movies_records.append({
        "movie_id": int(row["iid"]),
        "title": str(row["title"]),
        "genres": genres
    })


ratings_records = rating.to_dict(orient="records")

users_records = user_info.to_dict(orient="records")

# -------------------------

out_movies = os.path.join(DATA_DIR, "movies.json")
out_ratings = os.path.join(DATA_DIR, "ratings.json")
out_users = os.path.join(DATA_DIR, "users.json")

with open(out_movies, "w", encoding="utf-8") as f:
    json.dump(movies_records, f, ensure_ascii=False, indent=2)

with open(out_ratings, "w", encoding="utf-8") as f:
    json.dump(ratings_records, f, ensure_ascii=False, indent=2)

with open(out_users, "w", encoding="utf-8") as f:
    json.dump(users_records, f, ensure_ascii=False, indent=2)

print("Saved JSON files:")
print(" -", out_movies)
print(" -", out_ratings)
print(" -", out_users)