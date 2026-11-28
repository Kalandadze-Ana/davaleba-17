from django.shortcuts import render
from django.db.models import F, Q
from decimal import Decimal
from .models import Movie


def home(request):
    movies_by_price = Movie.objects.order_by("price")
    cheapest_five = Movie.objects.order_by("price")[:5]
    long_high_rated = Movie.objects.filter(rating__gt=8,duration__gt=120)
    titles_directors = Movie.objects.values("title", "director")
    price_range_movies = Movie.objects.filter(price__range=(20, 80))
    title_starts = Movie.objects.filter(Q(title__startswith="S") |Q(title__startswith="The"))
    long_or_cheap = Movie.objects.filter(Q(duration__gt=150) |Q(price__lt=30))
    fantasy_or_nolan = Movie.objects.filter(Q(genre="Fantasy", rating__gt=8) |Q(director="Christopher Nolan"))
    rating_above_price = Movie.objects.filter(rating__gt=F("price"))
    Movie.objects.update(price=F("price") + Decimal("5.00"))

    context = {
        "total": Movie.objects.count(),
        "movies_by_price": movies_by_price,
        "cheapest_five": cheapest_five,
        "long_high_rated": long_high_rated,
        "titles_directors": titles_directors,
        "price_range_movies": price_range_movies,
        "title_starts": title_starts,
        "long_or_cheap": long_or_cheap,
        "fantasy_or_nolan": fantasy_or_nolan,
        "rating_above_price": rating_above_price,
    }

    return render(request, "home.html", context)
