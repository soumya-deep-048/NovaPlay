from django.urls import path
from . import views

urlpatterns = [
    path('', views.series_list, name='series_list'),
    path('<int:id>/', views.series_detail, name='series_detail'),
    path("<int:id>/watch/", views.watch_series, name="watch_series"),
]