from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="books.index"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/links', views.links, name="books.links"),
    path('html5/text/formatting', views.formatting, name="books.formatting"),
    path('html5/listing', views.listing, name="books.listing"),
    path('html5/tables', views.tables, name="books.tables"),
    path('search', views.search, name="books.search"),
    path('simple/query', views.simple_query, name="books.simple_query"),
    path('complex/query', views.complex_query, name="books.complex_query"),
    path('lab8/task1', views.task1, name="books.task1"),
    path('lab8/task2', views.task2, name="books.task2"),
    path('lab8/task3', views.task3, name="books.task3"),
    path('lab8/task4', views.task4, name="books.task4"),
    path('lab8/task5', views.task5, name="books.task5"),
    path('lab8/task7', views.task7, name="books.task7"),
    path('lab9/task1', views.lab9_task1, name="books.lab9_task1"),
    path('lab9/task2', views.lab9_task2, name="books.lab9_task2"),
    path('lab9/task3', views.lab9_task3, name="books.lab9_task3"),
    path('lab9/task4', views.lab9_task4, name="books.lab9_task4"),
    path('lab9/task5', views.lab9_task5, name="books.lab9_task5"),
    path('lab9/task6', views.lab9_task6, name="books.lab9_task6"),
    # Lab 10 - Part 1 (Without Django Forms)
    path('lab9_part1/listbooks', views.lab9_part1_listbooks, name="books.lab9_part1.listbooks"),
    path('lab9_part1/addbook', views.lab9_part1_addbook, name="books.lab9_part1.addbook"),
    path('lab9_part1/editbook/<int:id>', views.lab9_part1_editbook, name="books.lab9_part1.editbook"),
    path('lab9_part1/deletebook/<int:id>', views.lab9_part1_deletebook, name="books.lab9_part1.deletebook"),

    # Lab 10 - Part 2 (With Django Forms)
    path('lab9_part2/listbooks', views.lab9_part2_listbooks, name="books.lab9_part2.listbooks"),
    path('lab9_part2/addbook', views.lab9_part2_addbook, name="books.lab9_part2.addbook"),
    path('lab9_part2/editbook/<int:id>', views.lab9_part2_editbook, name="books.lab9_part2.editbook"),
    path('lab9_part2/deletebook/<int:id>', views.lab9_part2_deletebook, name="books.lab9_part2.deletebook"),
    # Lab 11 - Task 1 (Student - One Address)
    path('lab11/task1/list', views.lab11_t1_list, name="books.lab11.t1_list"),
    path('lab11/task1/add', views.lab11_t1_add, name="books.lab11.t1_add"),
    path('lab11/task1/edit/<int:id>', views.lab11_t1_edit, name="books.lab11.t1_edit"),
    path('lab11/task1/delete/<int:id>', views.lab11_t1_delete, name="books.lab11.t1_delete"),

    # Lab 11 - Task 2 (Student2 - Many-to-Many Addresses)
    path('lab11/task2/list', views.lab11_t2_list, name="books.lab11.t2_list"),
    path('lab11/task2/add', views.lab11_t2_add, name="books.lab11.t2_add"),
    path('lab11/task2/edit/<int:id>', views.lab11_t2_edit, name="books.lab11.t2_edit"),
    path('lab11/task2/delete/<int:id>', views.lab11_t2_delete, name="books.lab11.t2_delete"),

    # Lab 11 - Task 3 (Image Upload)
    path('lab11/task3/list', views.lab11_t3_list, name="books.lab11.t3_list"),
    path('lab11/task3/add', views.lab11_t3_add, name="books.lab11.t3_add"),
]