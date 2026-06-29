from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Car


# Create your views here.
def create_car(request):
    new_car = Car.objects.create(
        brand="Chevrolet",
        model_name="Gentra",
        year=2024,
        price=13000.00
    )
    return HttpResponse(f"Mashina yaratildi: {new_car}")

def list_cars(request):
    cars = Car.objects.all()
    return render(request, 'cars/car_list.html', {'cars': cars})

def get_car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return HttpResponse(f"Mashina: {car.brand} {car.model_name}, Narxi: ${car.price}")