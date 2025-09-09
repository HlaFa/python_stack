from django.shortcuts import render,redirect

def index(request):
    if 'counter' not in request.session:
        request.session['counter']=0
        request.session['visits']=0

    request.session['counter'] += 1
    request.session['visits'] += 1

    context ={
    "counter" : request.session['counter'],
    "visits" : request.session['visits']   
     }
    return render(request,"index.html", context)


def destroy_session(request):
    request.session.flush()
    return redirect("/")

def increment_by_two(request):
    request.session['counter'] += 1
    return redirect("/")

def increment_by_form(request):
    amount=int(request.POST['amount'])-1
    request.session['counter'] += amount
    return redirect("/")



