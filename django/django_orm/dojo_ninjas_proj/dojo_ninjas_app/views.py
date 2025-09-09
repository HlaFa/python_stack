from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
def root(request):
     return HttpResponse("placeholder to later display a list of all blogs")