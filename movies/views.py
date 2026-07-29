from django.shortcuts import render, get_object_or_404
from .models import Movie, ContinueWatching
from reviews.models import Review


def movie_list(request):
    # Get selected genre from URL
    genre = request.GET.get("genre")

    # Filter movies by genre
    if genre:
        movies = Movie.objects.filter(genre=genre)
    else:
        movies = Movie.objects.all()

    # Get all unique genres
    genres = Movie.objects.values_list(
        "genre",
        flat=True
    ).distinct()

    # Continue Watching
    continue_movies = []

    if request.user.is_authenticated:
        continue_movies = ContinueWatching.objects.filter(
            user=request.user
        ).order_by("-watched_at")

    return render(request, "movies/movie_list.html", {
        "movies": movies,
        "genres": genres,
        "selected_genre": genre,
        "continue_movies": continue_movies,
    })


def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)

    if request.method == "POST" and request.user.is_authenticated:

        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        Review.objects.create(
            movie=movie,
            user=request.user,
            rating=rating,
            comment=comment
        )

    reviews = Review.objects.filter(
        movie=movie
    ).order_by("-created_at")

    return render(request, "movies/movie_detail.html", {
        "movie": movie,
        "reviews": reviews,
    })


def watch_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if request.user.is_authenticated:
        ContinueWatching.objects.update_or_create(
            user=request.user,
            movie=movie
        )

    return render(request, "movies/watch_movie.html", {
        "movie": movie
    })