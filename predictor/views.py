from django.shortcuts import render
from .forms import HouseForm
from .ml_model import predict_house

def home(request):

    result = None
    accuracy = None

    if request.method == "POST":

        form = HouseForm(request.POST)

        if form.is_valid():

            area = form.cleaned_data['area']
            bedrooms = form.cleaned_data['bedrooms']
            bathrooms = form.cleaned_data['bathrooms']
            floors = form.cleaned_data['floors']
            age = form.cleaned_data['age']
            location = form.cleaned_data['location']
            garage = form.cleaned_data['garage']

            result, accuracy = predict_house(area, bedrooms, bathrooms, floors, age, location, garage)

    else:
        form = HouseForm()

    return render(request,"index.html",{"form":form,"result":result,"accuracy":accuracy})