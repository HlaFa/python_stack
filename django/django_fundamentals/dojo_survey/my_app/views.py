from django.shortcuts import render
def index(request):
    return render(request,"index.html")
        
def create_user(request):
    if request.method == "POST":
        print("///////////////////")
        print(request.POST)
        name_from_form = request.POST['name']
        gender_from_form = request.POST['gender']
        location_from_form = request.POST['location']
        language_from_form =request.POST['language']
        comment_from_form =request.POST['comment']
        interests_from_form=request.POST.getlist('interests')

        context = {
        "name" : name_from_form,
        "gender" : gender_from_form,
        "location": location_from_form,
        "language":language_from_form,
        "comment":comment_from_form,
        "interests":interests_from_form
         }
        return render(request,"show.html",context)
    return render(request,"index.html")