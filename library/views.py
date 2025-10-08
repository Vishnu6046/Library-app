from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, category
from .forms import BookForm
from django.contrib import messages


# Create your views here.
def book_list(request):
    category_id = request.GET.get('category')
    if category_id:
        books = Book.objects.filter(category_id=category_id)
    else:
        books = Book.objects.all()
    
    categories = category.objects.all()
    return render(request, 'book_list.html', {'books': books, 'categories': categories})

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Book added successfully!')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form })        

def edit_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')

    else:
        form = BookForm(instance=book)

    return render(request, 'edit_book.html', {'form': form })

def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')

    return render(request, 'delete_book.html', {'book': book })