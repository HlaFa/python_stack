from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import *

def root(request):
    context = {
        "dojos": Dojo.objects.all()
    }
    return render(request, "index.html", context)

def create_dojo(request):
    if request.method == "POST":
        Dojo.objects.create(
            name=request.POST["name"],
            city=request.POST["city"],
            state=request.POST["state"]
        )
        return redirect("/")
    return redirect("/")

def create_ninja(request):
    if request.method == "POST":
        dojo = Dojo.objects.get(id=request.POST["dojo"])
        Ninja.objects.create(
            first_name=request.POST["first_name"],
            last_name=request.POST["last_name"],
            dojo=dojo
        )
        return redirect("/")
    return redirect("/")
