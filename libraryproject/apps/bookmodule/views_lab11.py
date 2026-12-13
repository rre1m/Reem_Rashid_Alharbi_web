from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import Student, Address, Student2, Address2, Product
from .forms_lab11 import (AddressForm, StudentForm, Address2Form,
                          Student2Form, ProductForm)

FORM_PAGE = 'bookmodule/lab11/form.html'


def _form_page(request, form, heading, button, back, multipart=False):
    return render(request, FORM_PAGE, {
        'form': form, 'heading': heading, 'button': button,
        'back_url': reverse(back), 'multipart': multipart,
    })


# =====================================================================
# Task 1: students with ONE address (ForeignKey)
# =====================================================================
@login_required
def t1_list(request):
    students = Student.objects.select_related('address').order_by('id')
    return render(request, 'bookmodule/lab11/task1/list.html', {'students': students})


@login_required
def t1_add_student(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        Student.objects.create(**form.cleaned_data)
        return redirect('books.lab11_t1_list')
    return _form_page(request, form, 'Add a student', 'Add', 'books.lab11_t1_list')


@login_required
def t1_edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    initial = {'name': student.name, 'age': student.age, 'address': student.address}
    form = StudentForm(request.POST or None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        student.name = form.cleaned_data['name']
        student.age = form.cleaned_data['age']
        student.address = form.cleaned_data['address']
        student.save()
        return redirect('books.lab11_t1_list')
    return _form_page(request, form, 'Edit student', 'Update', 'books.lab11_t1_list')


@login_required
def t1_delete_student(request, id):
    get_object_or_404(Student, id=id).delete()
    return redirect('books.lab11_t1_list')


@login_required
def t1_add_address(request):
    form = AddressForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        Address.objects.create(city=form.cleaned_data['city'])
        return redirect('books.lab11_t1_list')
    return _form_page(request, form, 'Add an address', 'Add', 'books.lab11_t1_list')


# =====================================================================
# Task 2: students with MANY addresses (ManyToManyField)
# =====================================================================
@login_required
def t2_list(request):
    students = Student2.objects.prefetch_related('addresses').order_by('id')
    return render(request, 'bookmodule/lab11/task2/list.html', {'students': students})


@login_required
def t2_add_student(request):
    form = Student2Form(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        student = Student2.objects.create(name=form.cleaned_data['name'],
                                          age=form.cleaned_data['age'])
        student.addresses.set(form.cleaned_data['addresses'])
        return redirect('books.lab11_t2_list')
    return _form_page(request, form, 'Add a student', 'Add', 'books.lab11_t2_list')


@login_required
def t2_edit_student(request, id):
    student = get_object_or_404(Student2, id=id)
    initial = {'name': student.name, 'age': student.age,
               'addresses': student.addresses.all()}
    form = Student2Form(request.POST or None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        student.name = form.cleaned_data['name']
        student.age = form.cleaned_data['age']
        student.save()
        student.addresses.set(form.cleaned_data['addresses'])
        return redirect('books.lab11_t2_list')
    return _form_page(request, form, 'Edit student', 'Update', 'books.lab11_t2_list')


@login_required
def t2_delete_student(request, id):
    get_object_or_404(Student2, id=id).delete()
    return redirect('books.lab11_t2_list')


@login_required
def t2_add_address(request):
    form = Address2Form(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        Address2.objects.create(city=form.cleaned_data['city'])
        return redirect('books.lab11_t2_list')
    return _form_page(request, form, 'Add an address', 'Add', 'books.lab11_t2_list')


# =====================================================================
# Task 3: products with images (file upload)
# =====================================================================
@login_required
def t3_list(request):
    products = Product.objects.order_by('id')
    return render(request, 'bookmodule/lab11/task3/list.html', {'products': products})


@login_required
def t3_add_product(request):
    form = ProductForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('books.lab11_t3_list')
    return _form_page(request, form, 'Add a product', 'Add', 'books.lab11_t3_list', multipart=True)


@login_required
def t3_edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, request.FILES or None, instance=product)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('books.lab11_t3_list')
    return _form_page(request, form, 'Edit product', 'Update', 'books.lab11_t3_list', multipart=True)


@login_required
def t3_delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.image.delete(save=False)
    product.delete()
    return redirect('books.lab11_t3_list')