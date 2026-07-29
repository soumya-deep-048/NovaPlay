from django.shortcuts import render
from movies.models import Movie
from series.models import Series


def search(request):

    query = request.GET.get("q")

    movies = Movie.objects.filter(title__icontains=query)

    series = Series.objects.filter(title__icontains=query)

    context = {

        "query": query,
        "movies": movies,
        "series": series,

    }

    return render(request,
                  "search.html",
                  context)