from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import WatchList
from movies.models import Movie
from series.models import Series


@login_required
def watchlist(request):
    watchlist = WatchList.objects.filter(user=request.user)

    return render(request, "watchlist/watchlist.html", {
        "watchlist": watchlist
    })


@login_required
def add_movie(request, id):
    movie = get_object_or_404(Movie, id=id)

    WatchList.objects.get_or_create(
        user=request.user,
        movie=movie
    )

    return redirect("watchlist")


@login_required
def add_series(request, id):
    series = get_object_or_404(Series, id=id)

    WatchList.objects.get_or_create(
        user=request.user,
        series=series
    )

    return redirect("watchlist")


@login_required
def remove_watchlist(request, id):
    item = get_object_or_404(
        WatchList,
        id=id,
        user=request.user
    )

    item.delete()

    return redirect("watchlist")