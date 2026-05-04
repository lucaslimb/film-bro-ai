import os
import requests
from dotenv import load_dotenv


load_dotenv()


class MovieContextEngine:
    def __init__(self):
        self.api_key = os.getenv("TMDB_API_KEY")
        self.base_url = "https://api.themoviedb.org/3"

    def get_movie_context(self, movie_name):
        search_url = (
            f"{self.base_url}/search/movie"
        )

        response = requests.get(
            search_url,
            params={
                "api_key": self.api_key,
                "query": movie_name
            }
        )

        results = response.json()["results"]

        if not results:
            return None

        movie = results[0]

        movie_id = movie["id"]

        details_url = (
            f"{self.base_url}/movie/{movie_id}"
        )

        details_response = requests.get(
            details_url,
            params={
                "api_key": self.api_key,
                "append_to_response": "credits"
            }
        )

        details = details_response.json()

        director = None

        for person in details["credits"]["crew"]:
            if person["job"] == "Director":
                director = person["name"]
                break

        cast = [
            actor["name"]
            for actor in details["credits"]["cast"][:5]
        ]

        return {
            "title": details["title"],
            "overview": details["overview"],
            "genres": [
                genre["name"]
                for genre in details["genres"]
            ],
            "director": director,
            "cast": cast
        }