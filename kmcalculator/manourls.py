from django.urls import path
from.views import *

urlpatterns = [
    path("home",insertdet),
    path("details",details),
    path("admpanel",adminpanel),
    path("admview/<int:ins>",adminview,name="admview"),
    path("admedit/<int:ins>",adminedit,name="admedit"),
    path("admdelete/<int:ins>",admindelete,name="admdelete")
]