import json

FILENAME = "../../backups/data.json"


def get_movies():
    """Load all movies from the JSON file."""
    with open(FILENAME, "r") as file:
        return json.load(file)


def save_movies(movies):
    """Save all movies to the JSON file."""
    with open(FILENAME, "w") as file:
        json.dump(movies, file, indent=4)


def add_movie(title, year, rating):
    """Add a movie to the JSON file."""
    movies = get_movies()
    movies[title] = {"year": year, "rating": rating}
    save_movies(movies)


def delete_movie(title):
    """Delete a movie."""
    movies = get_movies()
    if title in movies:
        del movies[title]
        save_movies(movies)


def update_movie(title, rating):
    """Update rating of a movie."""
    movies = get_movies()
    if title in movies:
        movies[title]["rating"] = rating
        save_movies(movies)
