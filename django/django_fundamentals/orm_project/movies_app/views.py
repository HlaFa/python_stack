from django.shortcuts import render,redirect
from .models import Movei

# Create your views here.
def index(request):
    data={
        "movies":Movei.objects.all()
    }
    print(data)
    return render(request,"index.html",data)

def movie_form(request):
    return render(request,"movie_form.html")

def create_movie(request):
    if request.method=="POST":
        name=request.POST["name"]
        desc=request.POST["desc"]
        img=request.POST["img"]
        Movei.objects.create(name=name,desc=desc,img=img)
        print(name)
        return redirect("/")
    return redirect("/")