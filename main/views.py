from django.shortcuts import render
from datetime import datetime

def index(request):
    context = {
        "username": "Иван",
        "numbers": [1, 2, 3, 4, 5],
        "lesson": {
            "title": "Django урок",
            "author": "Петя"
        }
    }
    return render(request, "index.html", context)
# Create your views here.

def index(request):
    posts = [
        {"title": "Первая запись", "text": "Учусь Django"},
        {"title": "Вторая запись", "text": "Контекст работает!"}
    ]

    context = {
        "date": datetime.now(),
        "posts": posts
    }
    return render(request, "index.html", context)

def index(request):
    context = {
        "name": "Иван",
        "age": 20,
        "city": "Москва",
        "date": datetime.now(),
    }
    return render(request, "index.html", context)


