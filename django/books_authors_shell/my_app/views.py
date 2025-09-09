from django.shortcuts import render,redirect,get_object_or_404
from .models import *

# Create your views here.
def index(request):
    context = {
        "books": Book.objects.all()
    }
    return render(request, "index.html", context)

def add_book(request):
    if request.method == "POST":
        Book.objects.create(
            title=request.POST['title'],
            desc=request.POST['description']
        )
    return redirect('/')  

def view_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    # book = Book.objects.get(id=book_id)
    context={
        "book":book,
        "all_authors": Author.objects.exclude(books=book)    }
    return render(request,"view_book.html", context)

def add_author_to_book(request, book_id):
    if request.method == "POST":
        author_id = request.POST.get('author_id')
        if author_id: 
            author = Author.objects.get(id=author_id)
            book = Book.objects.get(id=book_id)
            book.authors.add(author)
    return redirect('view_book', book_id=book_id)

def authors(request):
    context = {
        "authors": Author.objects.all()
    }
    return render(request, "authors_index.html", context)

def add_author(request):
    if request.method == "POST":
        Author.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            notes=request.POST['notes']
        )
    return redirect('/authors')


def view_author(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    context = {
        "author": author,
        "all_books": Book.objects.exclude(authors=author)  
    }
    return render(request, "view_author.html", context)

def add_book_to_author(request, author_id):
    if request.method == "POST":
        book_id = request.POST.get('book_id')
        if book_id:
            book = Book.objects.get(id=request.POST['book_id'])
            author = Author.objects.get(id=author_id)
            author.books.add(book)
    return redirect(f'/authors/{author_id}',author_id=author_id)