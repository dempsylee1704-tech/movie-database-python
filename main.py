import random
from dotenv import load_dotenv
load_dotenv()
from movie_database.storage import movie_storage_sql as storage
from movie_database.api import omdb_api


# --------------------------
#   Movie Program Functions
# --------------------------

def show_menu():
    print("""
Menu:
0. Exit
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating
9. Filter by year
10. Generate website
""")


def get_choice():
    value = input("Enter choice (0-10): ")
    if value == "":
        print("You must enter a number between 0 and 10.")
        return None
    try:
        choice = int(value)
    except ValueError:
        print("Invalid input! Enter a number.")
        return None
    if choice < 0 or choice > 10:
        print("Invalid number, only numbers from 0-10!")
        return None
    return choice


def command_list_movies():
    """Retrieve and display all movies from the database."""
    movies = storage.list_movies()
    print(f"{len(movies)} movies in total")
    for movie, data in movies.items():
        print(f"{movie} ({data['year']}): {data['rating']}")


def command_add_movie():
    """Add a movie to the database"""
    movies = storage.list_movies()
    title = (input("Enter movie title: "))
    if title in movies:
        print("Movie already exists.")
        return
    else:
        result = omdb_api.get_request_from_api(title)
        if isinstance(result, str):
            print(result)
            return
        else:
            api_title = result[0]
            year = result[1]
            rating = result[2]
            poster = result[3]
            storage.add_movie(api_title, year, rating, poster)




def command_delete_movie():
    """Delete movie from Database"""
    movies = storage.list_movies()

    title = input("Enter movie title to delete: ").strip()
    if title not in movies:
        print(f"Movie {title} not found.")
        return

    storage.delete_movie(title)


def command_update_movie():
    """Update movie from Database"""
    movies = storage.list_movies()

    title = input("Enter movie title to update: ").strip()
    if title not in movies:
        print(f"Movie {title} not found.")
        return

    try:
        new_rating = float(input("Enter new rating (1-10): "))
    except ValueError:
        print("Invalid rating.")
        return

    storage.update_movie(title, new_rating)



def command_show_stats():
    """Show movie stats from Database"""
    movies = storage.list_movies()
    if not movies:
        print("No movies in database.")
        return

    ratings = [data["rating"] for data in movies.values()]
    average = sum(ratings) / len(ratings)

    ratings_sorted = sorted(ratings)
    n = len(ratings_sorted)

    if n % 2 == 1:
        median = ratings_sorted[n // 2]
    else:
        median = (ratings_sorted[n // 2 - 1] + ratings_sorted[n // 2]) / 2

    max_rating = max(ratings)
    min_rating = min(ratings)

    best_movies = [title for title, data in movies.items() if data["rating"] == max_rating]
    worst_movies = [title for title, data in movies.items() if data["rating"] == min_rating]

    print("\n--- Movie Statistics ---")
    print(f"Average rating: {average:.2f}")
    print(f"Median rating: {median:.2f}")
    print(f"Best movie(s): {', '.join(best_movies)} ({max_rating})")
    print(f"Worst movie(s): {', '.join(worst_movies)} ({min_rating})")


def command_random_movie():
    """Selects and shows a random movie from database"""
    movies = storage.list_movies()
    if not movies:
        print("No movies in database.")
        return

    title = random.choice(list(movies.keys()))
    info = movies[title]
    print(f"Random movie: {title} — Rating {info['rating']}, Year {info['year']}")


def command_search_movie():
    """Searches for a movie from database"""
    movies = storage.list_movies()
    term = input("Enter part of a movie name: ").lower()

    found = [
        f"{title}: Rating {data['rating']}, Year {data['year']}"
        for title, data in movies.items()
        if term in title.lower()
    ]

    if found:
        print("\n".join(found))
    else:
        print("No matching movies found.")


def command_sort_movies():
    """Sorts all movies from Database"""
    movies = storage.list_movies()
    if not movies:
        print("No movies in database.")
        return

    sorted_movies = sorted(
        movies.items(),
        key=lambda item: item[1]["rating"],
        reverse=True
    )

    print("\nMovies sorted by rating:")
    for title, data in sorted_movies:
        print(f"{title}: {data['rating']} ({data['year']})")


def command_filter_by_year():
    """Filters movies by year in database"""
    movies = storage.list_movies()
    try:
        year = int(input("Enter year to filter: "))
    except ValueError:
        print("Invalid year.")
        return

    filtered = [
        f"{title}: {data['rating']}"
        for title, data in movies.items()
        if data["year"] == year
    ]

    if filtered:
        print("\n".join(filtered))
    else:
        print("No movies found for that year.")


def command_generate_website():
    """Fetches all details required for the movies
     and turns it with the template into a website"""
    movies = storage.list_movies()
    collect_grid_html = ""
    for movie_title, data_dict in movies.items():
        collect_grid_html += ("<li> \n" 
                                "<div class='movie'> \n"
                                    f"<img class='movie-poster' src='{data_dict['poster']}' /> \n"
                                    f"<div class='movie-title'>{movie_title}</div> \n"
                                    f"<div class='movie-year'>{data_dict['year']}</div> \n"
                                "</div> \n"
                              "</li>")

    with open("_static/index_template.html") as template:
        template_html = template.read()
        replace_title = template_html.replace("__TEMPLATE_TITLE__", "My Movies Database")
        final_html= replace_title.replace("__TEMPLATE_MOVIE_GRID__", collect_grid_html)

    with open("_static/index.html", "w", encoding="utf-8") as f:
        f.write(final_html)
        print("Website was generated successfully.")


def enter_to_continue():
    input("\nPress Enter to continue...")


# --------------------------
#           MAIN
# --------------------------

def main():
    print("\n********** My Movies Database **********")

    while True:
        show_menu()
        choice = get_choice()
        if choice is None:
            continue

        if choice == 0:
            print("Bye!")
            break
        elif choice == 1:
            command_list_movies()
        elif choice == 2:
            command_add_movie()
        elif choice == 3:
            command_delete_movie()
        elif choice == 4:
            command_update_movie()
        elif choice == 5:
            command_show_stats()
        elif choice == 6:
            command_random_movie()
        elif choice == 7:
            command_search_movie()
        elif choice == 8:
            command_sort_movies()
        elif choice == 9:
            command_filter_by_year()
        elif choice == 10:
            command_generate_website()

        enter_to_continue()


if __name__ == "__main__":
    main()
