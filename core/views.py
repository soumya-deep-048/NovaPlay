from django.shortcuts import render
from movies.models import Movie, ContinueWatching
from series.models import Series


def home(request):

    # Latest Movies
    movies = Movie.objects.all().order_by("-created_at")

    # Featured Movie (Latest Movie)
    featured_movie = movies.first()

    # Latest Series
    series = Series.objects.all().order_by("-created_at")[:8]

    # Continue Watching
    continue_movies = []

    if request.user.is_authenticated:
        continue_movies = ContinueWatching.objects.filter(
            user=request.user
        ).order_by("-watched_at")

    # Recommended Movies (Random 4)
    recommended_movies = Movie.objects.order_by("?")[:4]

    context = {
        "movies": movies,
        "featured_movie": featured_movie,
        "series": series,
        "continue_movies": continue_movies,
        "recommended_movies": recommended_movies,
    }

    return render(request, "home.html", context)


def search(request):

    query = request.GET.get("q", "")

    movies = Movie.objects.filter(
        title__icontains=query
    )

    series = Series.objects.filter(
        title__icontains=query
    )

    context = {
        "query": query,
        "movies": movies,
        "series": series,
    }

    return render(request, "search.html", context)