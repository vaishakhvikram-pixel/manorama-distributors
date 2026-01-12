from django.shortcuts import redirect, render
from .models import *
from .forms import *
# Create your views here.


# for details table
def details(request):
    mod = insertdetails.objects.all()
    return render(request,"detailspage.html",{"mod":mod})



# for insert details
def insertdet(request):
    if request.method == "POST":
        form = insertdetailsform(request.POST)
        if form.is_valid():
            form.save()
            return redirect(details)
    else:
        form = insertdetailsform
    return render(request,"insertdet.html",{"form":form})


def adminpanel(request):
    data = insertdetails.objects.all()
    return render(request,"adminpanel.html",{"data":data})


def adminview(request,ins):
    pro = insertdetails.objects.get(id=ins)
    return render(request,"adminview.html",{"pro":pro})


def adminedit(request,ins):
    pro = insertdetails.objects.get(id=ins)
    if request.method == "POST":
        form = insertdetailsform(request.POST, instance=pro)
        if form.is_valid():
            form.save()
            return redirect(adminpanel)
    else:
        form = insertdetailsform(instance=pro)
    return render(request, "adminedit.html", {"form": form})


def admindelete(request,ins):
    pro = insertdetails.objects.get(id=ins)
    if request.method == "POST":
        pro.delete()
        return redirect(adminpanel)
    return render(request, "admindelete.html", {"pro": pro})




