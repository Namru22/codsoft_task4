import pandas as pd

# Sample movie dataset
movies = {
    "Movie": [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "Titanic",
        "Avatar",
        "Avengers: Endgame",
        "Iron Man",
        "Doctor Strange",
        "The Conjuring",
        "Insidious"
    ],
    "Genre": [
        "Sci-Fi",
        "Sci-Fi",
        "Action",
        "Romance",
        "Sci-Fi",
        "Action",
        "Action",
        "Fantasy",
        "Horror",
        "Horror"
    ]
}

df = pd.DataFrame(movies)

def recommend_movies(genre):
    recommended = df[df["Genre"].str.lower() == genre.lower()]

    if recommended.empty:
        print("\nNo movies found in this genre.")
    else:
        print(f"\nRecommended {genre} movies:\n")
        for i, movie in enumerate(recommended["Movie"], start=1):
            print(f"{i}. {movie}")

def display_genres():
    genres = df["Genre"].unique()

    print("\nAvailable Genres:")
    for genre in genres:
        print("-", genre)

def main():
    print("=== Movie Recommendation System ===")

    while True:
        display_genres()

        genre = input("\nEnter a genre: ")
        recommend_movies(genre)

        choice = input("\nDo you want another recommendation? (yes/no): ").lower()
        if choice != "yes":
            print("\nThank you for using the Movie Recommendation System!")
            break

if __name__ == "__main__":
    main()