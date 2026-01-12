from dataclasses import fields
from pyexpat import model
from django import forms
from .models import *


class insrertkmform(forms.ModelForm):
    class Meta:
        model = insertkm
        fields = ["starting_km","ending_km"]


class insertdetailsform(forms.ModelForm):
    class Meta:
        model = insertdetails
        fields = ["places_travelled","purpose","start_km","end_km","rate_per_km","others"]

    def clean_places_travelled(self):
        data = self.cleaned_data['places_travelled']
        return data.upper()