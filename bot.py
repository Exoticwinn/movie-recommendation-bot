import os
import telebot
import sqlite3
import random
import logic as db
from config import TOKEN


bot = telebot.TeleBot(TOKEN)

def format_movie(movie):
    """Форматирует карточку одного фильма."""
    if not movie:
        return "Nothing found."
    return (
        f"Title: {movie['title']}\n"
        f"Year: {movie['realease_date']}\n"
        f"Genre: {movie['genre']}\n"
        f"Rating: {movie['vote_average']}\n\n"
        f"{movie['overview']}"
    )
@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "Hi! I’m a bot for finding and recommending movies. If you’d like to know more, just type a command /help.")

@bot.message_handler(commands=["help"])
def help_command(message):
    help_text = (
        "List of bot commands:\n\n"
        "/start — main menu and buttons\n"
        "/random — random movie\n"
        "/moviegenre — find a movie by genre\n"
        "/top — top 10 highest-rated movies\n"
        "/search — search by title, year, or rating\n"
        "/help — help with commands\n\n"
        "Examples for /search:\n"
        "/search <Movie title> — search by title\n"
        "/search 2000 — movies from 2020\n"
        "/search 8.5 — movies with a rating of 8.5 or higher\n\n"
    )
    bot.send_message(message.chat.id, help_text)
# Рандом фильм
@bot.message_handler(commands=["random"])
def random_command(message):
    movie = db.get_random_movie()
    bot.send_message(message.chat.id, format_movie(movie))

# Топовые фильмы
@bot.message_handler(commands=["top"])
def top_command(message):
    movies = db.get_top_movies()

    if not movies:
        bot.send_message(message.chat.id, "No films found.")
        return

    for movie in movies:
        bot.send_message(message.chat.id, format_movie(movie))

# Поиск фильма
@bot.message_handler(commands=["search"])
def search_command(message):
    text = message.text.replace("/search", "")

    if text == "":
        bot.send_message(message.chat.id, "Enter the title, year, or rating.")
        return

    movies = db.search_movies(text)

    if not movies:
        bot.send_message(message.chat.id, "Nothing found.")
        return

    for movie in movies:
        bot.send_message(message.chat.id, format_movie(movie))

# Жанр фильма
@bot.message_handler(commands=["moviegenre"])
def genre_command(message):
    genre = message.text.replace("/moviegenre", "")

    if genre == "":
        bot.send_message(message.chat.id, "State the film's genre.")
        return

    movies = db.get_movies_by_genre(genre)

    if not movies:
        bot.send_message(message.chat.id, "No films of this genre were found.")
        return

    for movie in movies:
        bot.send_message(message.chat.id, format_movie(movie))

# Запуск бота в режиме бесконечной обработки
bot.infinity_polling()