from django import forms

class HouseForm(forms.Form):

    area = forms.FloatField(label="Area (sqft)")
    bedrooms = forms.IntegerField()
    bathrooms = forms.IntegerField()
    floors = forms.IntegerField()
    age = forms.IntegerField(label="Age of House")
    location = forms.IntegerField(label="Location Score")
    garage = forms.IntegerField(label="Garage Spaces")