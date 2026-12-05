# Movie Recommender

A Python program that suggests movies by genre and mood.

You pick a genre (like comedy or sci-fi) and a mood (like happy or thoughtful), and it shows the top 5 matching movies, sorted by rating. If there aren't 5 exact matches, it fills the list with movies that match the genre or the mood.

## How to run it

You need Python 3.

```
python recommender.py
```

## Example

```
=== Movie Recommender ===

What genre do you want?
Options: action, animation, comedy, drama, horror, romance, sci-fi
> sci-fi

What mood are you in?
Options: emotional, excited, happy, inspired, relaxed, scared, thoughtful
> thoughtful

Top picks for thoughtful sci-fi:
  1. Inception (sci-fi, thoughtful) - 8.8/10
  2. Interstellar (sci-fi, thoughtful) - 8.7/10
  3. Arrival (sci-fi, thoughtful) - 7.9/10

You might also like:
  1. The Matrix (sci-fi, excited) - 8.7/10
  2. Back to the Future (sci-fi, happy) - 8.5/10
```

## Files

- `movies.py`: the list of movies (title, genre, mood, rating)
- `recommender.py`: asks the questions and prints the recommendations

## Plans for Version 2

- Use a real dataset (MovieLens) with thousands of movies
- Recommend movies similar to ones you liked, using their genres and ratings
