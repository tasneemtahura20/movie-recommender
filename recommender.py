# Movie Recommender (Version 1)
# Asks for a genre and a mood, then prints the top 5 matching movies by rating.

from movies import movies

TOP_N = 5


def get_options(key):
    """Return the sorted list of unique values for a key, like all genres."""
    options = []
    for movie in movies:
        if movie[key] not in options:
            options.append(movie[key])
    return sorted(options)


def ask(question, options):
    """Keep asking until the user types one of the options."""
    print(f"\n{question}")
    print("Options: " + ", ".join(options))
    while True:
        answer = input("> ").strip().lower()
        if answer in options:
            return answer
        print("Not an option, try again.")


def recommend(genre, mood):
    """Find the best movies for a genre and mood.

    Movies matching both come first. If there aren't enough,
    fill the list with movies that match only the genre or only the mood.
    """
    both = [m for m in movies if m["genre"] == genre and m["mood"] == mood]
    one = [m for m in movies if (m["genre"] == genre) != (m["mood"] == mood)]

    both.sort(key=lambda m: m["rating"], reverse=True)
    one.sort(key=lambda m: m["rating"], reverse=True)
    return both, one[: max(0, TOP_N - len(both))]


def show(title, results):
    if not results:
        return
    print(f"\n{title}")
    for i, movie in enumerate(results, start=1):
        print(f"  {i}. {movie['title']} ({movie['genre']}, {movie['mood']}) - {movie['rating']}/10")


def main():
    print("=== Movie Recommender ===")
    while True:
        genre = ask("What genre do you want?", get_options("genre"))
        mood = ask("What mood are you in?", get_options("mood"))

        both, close = recommend(genre, mood)
        show(f"Top picks for {mood} {genre}:", both[:TOP_N])
        if close:
            show("You might also like:" if both else "No exact match, but try these:", close)

        again = input("\nAnother recommendation? (y/n) ").strip().lower()
        if again != "y":
            print("Enjoy your movie!")
            break


if __name__ == "__main__":
    main()
