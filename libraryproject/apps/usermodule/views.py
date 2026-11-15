from django.shortcuts import render
from django.db.models import Sum, Avg, Min, Max, Count, Q, OuterRef, Subquery
from django.db.models.functions import Coalesce
from .models import Book, Publisher, Author

def lab9_task1(request):
    total = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0
    books = list(Book.objects.all())
    for b in books:
        b.percentage = round((b.quantity / total) * 100, 2) if total else 0
    return render(request, 'usermodule/lab9/task1.html', {'books': books})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Coalesce(Sum('book__quantity'), 0))
    return render(request, 'usermodule/lab9/task2.html', {'publishers': publishers})

def lab9_task3(request):
    oldest = Book.objects.filter(publisher=OuterRef('pk')).order_by('pubdate')
    publishers = Publisher.objects.annotate(
        oldest_title=Subquery(oldest.values('title')[:1]),
        oldest_date=Subquery(oldest.values('pubdate')[:1]),
    )
    return render(request, 'usermodule/lab9/task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price'),
    )
    return render(request, 'usermodule/lab9/task4.html', {'publishers': publishers})

def lab9_task5(request):
    good = Q(book__rating__gte=4)
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=good),
        high_rated_quantity=Coalesce(Sum('book__quantity', filter=good), 0),
    )
    return render(request, 'usermodule/lab9/task5.html', {'publishers': publishers})

def lab9_task6(request):
    cond = Q(book__price__gt=50, book__quantity__lt=5, book__quantity__gte=1)
    publishers = Publisher.objects.annotate(filtered_count=Count('book', filter=cond))
    return render(request, 'usermodule/lab9/task6.html', {'publishers': publishers})