import requests
import os



BASE_URL = "http://www.omdbapi.com/"
apikey = os.getenv("OMDB_API_KEY")

if not apikey:
    raise RuntimeError("OMDB_API_KEY not found")

def get_request_from_api(movie_title):
    try:
        res = requests.get(BASE_URL, params = {"apikey": apikey, "t": movie_title})
        data = res.json()

        if data["Response"] == "False":
            return data["Error"]
        else:
            return data['Title'], int(data['Year']), float(data['imdbRating']), data['Poster']

    except requests.RequestException:
        return "API not accessible. Please try again later"



if __name__ == "__main__":
    print(get_request_from_api("Titanic"))