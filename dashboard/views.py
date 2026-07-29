from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from movies.models import ContinueWatching
from watchlist.models import WatchList
from reviews.models import Review


@login_required
def dashboard(request):

    continue_movies = ContinueWatching.objects.filter(
        user=request.user
    ).order_by("-watched_at")

    watchlist = WatchList.objects.filter(
        user=request.user
    )

    reviews = Review.objects.filter(
        user=request.user
    ).order_by("-created_at")

    context = {

        "continue_movies": continue_movies,

        "watchlist_count": watchlist.count(),

        "reviews_count": reviews.count(),

        "watched_count": continue_movies.count(),

        "recent_reviews": reviews[:5],

    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )