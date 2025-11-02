from django.shortcuts import render
def home_view(request):
    return render(request, 'home.html')

def films_view(request):
    movies = [
        {"title": "A quiet place part 2", "rating": 8.8},
        {"title": "The sausage party", "rating": 7.0},
        {"title": "Under the tuscan sun", "rating": 8.6},
        {"title": "Parasite", "rating": 8.5},
        {"title": "A quiet place", "rating": 9.3},
    ]
    context = {
        "movies": movies
    }
    return render(request, "films.html", context)
