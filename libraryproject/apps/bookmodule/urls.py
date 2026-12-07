from django.urls import path
from . import views
from apps.usermodule import views as views9
from . import views_lab10 as views10
from . import views_lab11 as views11
urlpatterns = [
    # Lab 5
    path("html5/links", views.links_page, name="books.lab5_links"),
    path("html5/text/formatting", views.text_formatting, name="books.lab5_text_formatting"),
    path("html5/listing", views.listing_page, name="books.lab5_listing"),
    path("html5/tables", views.tables_page, name="books.lab5_tables"),
    # Lab 4
    path("", views.index, name="books.index"),
    path("list_books/", views.list_books, name="books.list_books"),
    path("<int:bookId>/", views.viewbook, name="books.view_one_book"),
    path("aboutus/", views.aboutus, name="books.aboutus"),
    # Lab 3
    path("index2/<int:val1>/", views.index2),
    # Lab 6
    path("search", views.search, name="books.search"),
    # Lab 7
    path("simple/query", views.simple_query, name="books.simple_query"),
    path("complex/query", views.complex_query, name="books.complex_query"),
    # Lab 8
    path("lab8/task1", views.lab8_task1, name="books.lab8_task1"),
    path("lab8/task2", views.lab8_task2, name="books.lab8_task2"),
    path("lab8/task3", views.lab8_task3, name="books.lab8_task3"),
    path("lab8/task4", views.lab8_task4, name="books.lab8_task4"),
    path("lab8/task5", views.lab8_task5, name="books.lab8_task5"),
    path("lab8/task7", views.lab8_task7, name="books.lab8_task7"),
    # Lab 9
    path("lab9/task1", views9.lab9_task1, name="books.lab9_task1"),
    path("lab9/task2", views9.lab9_task2, name="books.lab9_task2"),
    path("lab9/task3", views9.lab9_task3, name="books.lab9_task3"),
    path("lab9/task4", views9.lab9_task4, name="books.lab9_task4"),
    path("lab9/task5", views9.lab9_task5, name="books.lab9_task5"),
    path("lab9/task6", views9.lab9_task6, name="books.lab9_task6"),
        # Lab 10 - Part 1 (without Django forms)
    path("lab9_part1/listbooks", views10.p1_list, name="books.lab10_p1_list"),
    path("lab9_part1/addbook", views10.p1_add, name="books.lab10_p1_add"),
    path("lab9_part1/editbook/<int:id>", views10.p1_edit, name="books.lab10_p1_edit"),
    path("lab9_part1/deletebook/<int:id>", views10.p1_delete, name="books.lab10_p1_delete"),
    # Lab 10 - Part 2 (with Django forms)
    path("lab9_part2/listbooks", views10.p2_list, name="books.lab10_p2_list"),
    path("lab9_part2/addbook", views10.p2_add, name="books.lab10_p2_add"),
    path("lab9_part2/editbook/<int:id>", views10.p2_edit, name="books.lab10_p2_edit"),
    path("lab9_part2/deletebook/<int:id>", views10.p2_delete, name="books.lab10_p2_delete"),
    # Lab 11 - Task 1 (one address per student)
    path("lab11/task1/students", views11.t1_list, name="books.lab11_t1_list"),
    path("lab11/task1/addstudent", views11.t1_add_student, name="books.lab11_t1_add"),
    path("lab11/task1/editstudent/<int:id>", views11.t1_edit_student, name="books.lab11_t1_edit"),
    path("lab11/task1/deletestudent/<int:id>", views11.t1_delete_student, name="books.lab11_t1_delete"),
    path("lab11/task1/addaddress", views11.t1_add_address, name="books.lab11_t1_addaddress"),
    # Lab 11 - Task 2 (many addresses per student)
    path("lab11/task2/students", views11.t2_list, name="books.lab11_t2_list"),
    path("lab11/task2/addstudent", views11.t2_add_student, name="books.lab11_t2_add"),
    path("lab11/task2/editstudent/<int:id>", views11.t2_edit_student, name="books.lab11_t2_edit"),
    path("lab11/task2/deletestudent/<int:id>", views11.t2_delete_student, name="books.lab11_t2_delete"),
    path("lab11/task2/addaddress", views11.t2_add_address, name="books.lab11_t2_addaddress"),
    # Lab 11 - Task 3 (images)
    path("lab11/task3/products", views11.t3_list, name="books.lab11_t3_list"),
    path("lab11/task3/addproduct", views11.t3_add_product, name="books.lab11_t3_add"),
    path("lab11/task3/editproduct/<int:id>", views11.t3_edit_product, name="books.lab11_t3_edit"),
    path("lab11/task3/deleteproduct/<int:id>", views11.t3_delete_product, name="books.lab11_t3_delete"),
]
