from django.shortcuts import render, HttpResponse
from .models import Boking
from django.db.models import Avg, Min, Max, Sum

# Create your views here.
def create_add(request):
    book1 = Boking.objects.create(name = "1984", author = "Джорджа Оруэлла",year_push = 1949)
    book2 = Boking.objects.create(name = "451 градус по Фаренгейту", author = "Рэй Брэдбери", year_push = 1953)
    book3 = Boking.objects.create(name = "Мастер и Маргарита", author = "Михаила Булгакова", year_push =1966)
    book4 = Boking.objects.create(name = "Убить пересмешника", author = "Харпер Ли", year_push =1960)
    book5 = Boking.objects.create(name = "Сто лет одиночества", author = "Габриэля Гарсиа Маркеса", year_push =1967)



def index(request):
    number = Boking.objects.count()
    print(number)


    avg_year = Boking.objects.aggregate(Avg("year_push"))
    print(avg_year)

    min_year = Boking.objects.aggregate(Min("year_push"))
    print(min_year)

    max_year = Boking.objects.aggregate(Max("year_push"))
    print(max_year)


    i = Boking.objects.annotate()
    print(i)

    return HttpResponse()
