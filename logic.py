import sqlite3


MAX_SEARCH_RESULTS = 10


def _get_movies(query, parameters=()):
    connection = sqlite3.connect("movie.db")
    movies = connection.execute(query, parameters).fetchall()
    connection.close()

    return [
        {
            "title": title,
            "release_date": release_date[:4],
            "vote_average": vote_average,
            "overview": overview,
            "genre": genre or "не указан",
        }
        for title, release_date, vote_average, overview, genre in movies
    ]


def get_random_movie():
    movies = _get_movies(
        """
        SELECT movies.title, movies.release_date, movies.vote_average,
               movies.overview, GROUP_CONCAT(genres.genre)
        FROM movies
        LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
        LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
        GROUP BY movies.id
        ORDER BY RANDOM()
        LIMIT 1
        """
    )
    return movies[0] if movies else None


def get_top_movies():
    return _get_movies(
        """
        SELECT movies.title, movies.release_date, movies.vote_average,
               movies.overview, GROUP_CONCAT(genres.genre)
        FROM movies
        LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
        LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
        GROUP BY movies.id
        ORDER BY movies.vote_average DESC, movies.vote_count DESC
        LIMIT 10
        """
    )


def search_movies(text):
    text = text.strip()

    if text.isdigit() and len(text) == 4:
        query = """
            SELECT movies.title, movies.release_date, movies.vote_average,
                   movies.overview, GROUP_CONCAT(genres.genre)
            FROM movies
            LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
            LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
            WHERE movies.release_date LIKE ?
            GROUP BY movies.id
            ORDER BY movies.vote_average DESC
            LIMIT ?
        """
        return _get_movies(query, (text + "%", MAX_SEARCH_RESULTS))

    if text.replace(".", "", 1).isdigit():
        query = """
            SELECT movies.title, movies.release_date, movies.vote_average,
                   movies.overview, GROUP_CONCAT(genres.genre)
            FROM movies
            LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
            LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
            WHERE movies.vote_average >= ?
            GROUP BY movies.id
            ORDER BY movies.vote_average DESC
            LIMIT ?
        """
        return _get_movies(query, (float(text), MAX_SEARCH_RESULTS))

    query = """
        SELECT movies.title, movies.release_date, movies.vote_average,
               movies.overview, GROUP_CONCAT(genres.genre)
        FROM movies
        LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
        LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
        WHERE movies.title LIKE ?
        GROUP BY movies.id
        ORDER BY movies.vote_average DESC
        LIMIT ?
    """
    return _get_movies(query, ("%" + text + "%", MAX_SEARCH_RESULTS))


def get_movies_by_genre(genre):
    query = """
        SELECT movies.title, movies.release_date, movies.vote_average,
               movies.overview, GROUP_CONCAT(genres.genre)
        FROM movies
        LEFT JOIN movies_genres ON movies.id = movies_genres.movie_id
        LEFT JOIN genres ON movies_genres.genre_id = genres.genre_id
        WHERE movies.id IN (
            SELECT movies_genres.movie_id
            FROM movies_genres
            JOIN genres ON movies_genres.genre_id = genres.genre_id
            WHERE genres.genre LIKE ?
        )
        GROUP BY movies.id
        ORDER BY movies.vote_average DESC
        LIMIT ?
    """
    return _get_movies(query, ("%" + genre.strip() + "%", MAX_SEARCH_RESULTS))


def get_genres():
    connection = sqlite3.connect("movie.db")
    genres = connection.execute(
        "SELECT genre FROM genres WHERE genre != '' ORDER BY genre"
    ).fetchall()
    connection.close()

    return [genre[0] for genre in genres]
