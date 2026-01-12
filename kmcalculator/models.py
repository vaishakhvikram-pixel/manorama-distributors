from pickle import TRUE
from random import choices
from django.db import models

# Create your models here.

class insertkm(models.Model):
    model_name = models.CharField(max_length=100)
    starting_km = models.FloatField()
    ending_km = models.FloatField()

    def __str__(self):
        return self.model_name
    
class insertdetails(models.Model):

    PURPOSE_CHOICES = [

        ("supply","supply"),
        ("collect money","collect money"),
        ("Take back unsold","Take back unsold"),
        ("other","other")
    ]

    date = models.DateField(auto_now_add=True)
    places_travelled = models.CharField(max_length=100)
    purpose = models.CharField(choices=PURPOSE_CHOICES, default='supply')
    start_km = models.FloatField()
    end_km = models.FloatField()
    rate_per_km = models.FloatField(default=3)
    others = models.FloatField(null=True,blank=True) 

    def __str__(self):
        return str(self.date)

    @property
    def total_km(self):
        return self.end_km - self.start_km

    @property
    def amount(self):
        return self.total_km * self.rate_per_km

    @property
    def total_cost(self):
        other_expenses = self.others if self.others is not None else 0
        return self.amount + other_expenses
