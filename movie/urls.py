from django.urls import path
from .views import Movielist, Moviedetail

urlpatterns = [
    path("movie/", Movielist.as_view(), name='movie-list'),
    path("movie/<int:pk>/", Moviedetail.as_view(), name='movie-detail'),
]