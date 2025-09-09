from django.shortcuts import render,get_object_or_404
from .models import *

# Create your views here.
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
def root(request):
    return redirect('show_list')

def index(request):
    context={
        "shows":Show.objects.all()
    }
    return render(request,"index.html",context)

def new(request):
    return render(request,"new.html")

def create(request):
    if request.method == "POST":
        show = Show.objects.create(
            title=request.POST['title'],
            network=request.POST['network'],
            release_date=request.POST['release_date'],
            description=request.POST['description']
        )
        return redirect('show_detail', id=show.id)
    return redirect('show_list')

def show(request, id):
    context = {
        "show": get_object_or_404(Show, id=id)
    }
    return render(request, "show.html", context)

def edit(request, id):
    context = {
        "show": get_object_or_404(Show, id=id)
    }
    return render(request, "edit.html", context)

def update(request, id):
    if request.method == "POST":
        show = get_object_or_404(Show, id=id)
        show.title = request.POST['title']
        show.network = request.POST['network']
        show.release_date = request.POST['release_date']
        show.description = request.POST['description']
        show.save()
        return redirect('show_detail', id=show.id)
    return redirect('show_list')

def destroy(request, id):
    if request.method == "POST":
        show = get_object_or_404(Show, id=id)
        show.delete()
    return redirect('show_list')