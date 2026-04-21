from django.urls import path
from .views import GenreListAPIView, MovieListAPIView, MovieDetailAPIView, RatingListCreateAPIView, ReviewListCreateAPIView, WatchlistAPIView, WatchlistDeleteAPIView, Subscription, BuySubscriptionAPIView, SubscriptionAPIView, ReviewDetailAPIView, CurrentUserAPIView, SemanticMovieSearchAPIView

urlpatterns = [
    path('genres/', GenreListAPIView.as_view(), name='genre-list'),
    path('movies/', MovieListAPIView.as_view(), name='movie-list'),
    path('movies/<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('ratings/', RatingListCreateAPIView.as_view(), name='rating-list-create'),
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list'),
    path('watchlist/', WatchlistAPIView.as_view(), name='watchlist'),
    path('watchlist/<int:pk>/', WatchlistDeleteAPIView.as_view(), name='watchlist-delete'),
    path('subscription/', SubscriptionAPIView.as_view(), name='subscription'),
    path('subscription/buy/', BuySubscriptionAPIView.as_view(), name='buy-subscription'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('auth/me/', CurrentUserAPIView.as_view(), name='current-user'),
    path('movies/semantic-search/', SemanticMovieSearchAPIView.as_view(), name='semantic-movie-search'),

]
