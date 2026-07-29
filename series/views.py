from django.shortcuts import render, get_object_or_404
from .models import Series


def series_list(request):
    series = Series.objects.all()

    return render(request, "series/series_list.html", {
        "series": series
    })
def series_detail(request, id):
    series = get_object_or_404(Series, id=id)

    return render(request, "series/series_detail.html", {
        "series": series
    })
def watch_series(request, id):
    series = get_object_or_404(Series, id=id)
    return render(request, "series/watch_series.html", {
        "series": series
    })