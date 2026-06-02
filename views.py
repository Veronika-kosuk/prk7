from django.shortcuts import render, get_object_or_404
from .models import Book

def index(request):
    books = Book.objects.all()
    return render(request, 'index.html', {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'book_detail.html', {'book': book})

def books_with_multiple_a(request):
    books = Book.objects.filter(
        title__iregex=r'[аА].*[аА]'
    )
    return render(
        request, 
        'books_with_a.html', 
        {'books': books}
    )
