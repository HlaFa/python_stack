from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome to the Home Page!")

def register(request):
    return HttpResponse("placeholder for users to create a new user record.")

def login(request):
    return HttpResponse("placeholder for users to log in.")

def users_list(request):
    return HttpResponse("placeholder to display all the list of users later")
