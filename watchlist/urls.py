from django.urls import path
from . import views

urlpatterns = [
    path("", views.watchlist, name="watchlist"),
    path("add/movie/<int:id>/", views.add_movie, name="add_movie"),
    path("add/series/<int:id>/", views.add_series, name="add_series"),
    path("remove/<int:id>/", views.remove_watchlist, name="remove_watchlist"),
]