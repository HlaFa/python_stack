from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from .models import*
def root(request):
     context={
          "all_dojo":Dojo.objects.all()
     }
     return render(request,"index.html",context)

def add_dojo(request):
    if request.method =="POST":
         Dojo.objects.create(
              name=request.POST["name"],
              city=request.POST["city"],
              state=request.POST["state"]
         )
         return redirect("/") 
    return redirect("/") 

def add_ninja(request):
    if request.method =="POST":
         Ninja.objects.create(
              first_name=request.POST["fname"],
              last_name=request.POST["lname"],
              dojo=Dojo.objects.get(id=request.POST["dojo"])
         )
         return redirect("/") 
    return redirect("/") 

def delete_dojo(request, dojo_id):
    dojo = Dojo.objects.get(id=dojo_id)
    dojo.delete()
    return redirect("/")