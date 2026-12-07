from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


# =====================================================================
# Lab 10 - Part 1: CRUD without Django forms
# =====================================================================
def p1_list(request):
    books = Book.objects.all().order_by('id')
    return render(request, 'bookmodule/lab10/part1/list.html', {'books': books})


def _read_book_data(request):
    """Read and check the raw POST data. Returns (data, error)."""
    title = (request.POST.get('title') or '').strip()
    author = (request.POST.get('author') or '').strip()
    if not title or not author:
        return None, 'Title and author are required.'
    try:
        price = float(request.POST.get('price') or 0)
        edition = int(request.POST.get('edition') or 1)
    except ValueError:
        return None, 'Price must be a number and edition must be a whole number.'
    return {'title': title, 'author': author, 'price': price, 'edition': edition}, None


def p1_add(request):
    error = None
    if request.method == 'POST':
        data, error = _read_book_data(request)
        if data:
            Book.objects.create(**data)
            return redirect('books.lab10_p1_list')
    return render(request, 'bookmodule/lab10/part1/add.html', {'error': error})


def p1_edit(request, id):
    book = get_object_or_404(Book, id=id)
    error = None
    if request.method == 'POST':
        data, error = _read_book_data(request)
        if data:
            book.title = data['title']
            book.author = data['author']
            book.price = data['price']
            book.edition = data['edition']
            book.save()
            return redirect('books.lab10_p1_list')
    return render(request, 'bookmodule/lab10/part1/edit.html', {'book': book, 'error': error})


def p1_delete(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab10_p1_list')


# =====================================================================
# Lab 10 - Part 2: CRUD with Django forms (ModelForm + validation)
# =====================================================================
def p2_list(request):
    books = Book.objects.all().order_by('id')
    return render(request, 'bookmodule/lab10/part2/list.html', {'books': books})


def p2_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab10_p2_list')
    else:
        form = BookForm()
    return render(request, 'bookmodule/lab10/part2/form.html',
                  {'form': form, 'heading': 'Add a new book', 'button': 'Add'})


def p2_edit(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books.lab10_p2_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'bookmodule/lab10/part2/form.html',
                  {'form': form, 'heading': 'Edit book', 'button': 'Update'})


def p2_delete(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab10_p2_list')