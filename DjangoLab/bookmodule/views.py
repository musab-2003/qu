from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count, Sum, Avg, Max, Min, F, FloatField, ExpressionWrapper
from django.utils import timezone
from .models import Book, Address, Student, Publisher, Author, Address2, Student2, Gallery
from .forms import BookForm, StudentForm, Student2Form, GalleryForm
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, "bookmodule/index.html")

def list_books(request):
    return render(request, 'bookmodule/list_books.html')

def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')

def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')

def links(request):
    return render(request, 'bookmodule/links.html')

def formatting(request):
    return render(request, 'bookmodule/formatting.html')

def listing(request):
    return render(request, 'bookmodule/listing.html')

def tables(request):
    return render(request, 'bookmodule/tables.html')

def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]

def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower():
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True
            
            if contained:
                newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})
    
    return render(request, 'bookmodule/search.html')
def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')

def task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/task1.html', {'books': books})

def task2(request):
    books = Book.objects.filter(Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu')))
    return render(request, 'bookmodule/task2.html', {'books': books})

def task3(request):
    books = Book.objects.filter(~Q(edition__gt=3) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu')))
    return render(request, 'bookmodule/task3.html', {'books': books})

def task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/task4.html', {'books': books})

def task5(request):
    stats = Book.objects.aggregate(
        count=Count('id'),
        total=Sum('price'),
        average=Avg('price'),
        maximum=Max('price'),
        minimum=Min('price')
    )
    return render(request, 'bookmodule/task5.html', {'stats': stats})

def task7(request):
    cities = Address.objects.annotate(student_count=Count('student'))
    return render(request, 'bookmodule/task7.html', {'cities': cities})
def lab9_task1(request):
    total_qty = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1
    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            (F('quantity') * 100.0) / total_qty,
            output_field=FloatField()
        )
    )
    return render(request, 'bookmodule/lab9_task1.html', {'books': books})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})

def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book=Min('book__pubdate'))
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})

def lab9_task5(request):
    # Highly rated books assumed rating >= 4
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4))
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50, book__quantity__lt=5, book__quantity__gte=1)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})
# ================= Lab 10 - Part 1 (Without Django Forms) =================
def lab9_part1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p1_list.html', {'books': books})

def lab9_part1_addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        price = float(request.POST.get('price', 0))
        quantity = int(request.POST.get('quantity', 1))
        rating = int(request.POST.get('rating', 1))
        Book.objects.create(
            title=title, price=price, quantity=quantity,
            rating=rating, pubdate=timezone.now()
        )
        return redirect('books.lab9_part1.listbooks')
    return render(request, 'bookmodule/lab10_p1_add.html')

def lab9_part1_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.price = float(request.POST.get('price', 0))
        book.quantity = int(request.POST.get('quantity', 1))
        book.rating = int(request.POST.get('rating', 1))
        book.save()
        return redirect('books.lab9_part1.listbooks')
    return render(request, 'bookmodule/lab10_p1_edit.html', {'book': book})

def lab9_part1_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab9_part1.listbooks')


# ================= Lab 10 - Part 2 (With Django Forms) =================
def lab9_part2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p2_list.html', {'books': books})

def lab9_part2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.pubdate = timezone.now()
            book.save()
            return redirect('books.lab9_part2.listbooks')
    else:
        form = BookForm()
    return render(request, 'bookmodule/lab10_p2_form.html', {'form': form, 'action': 'Add Book'})

def lab9_part2_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books.lab9_part2.listbooks')
    else:
        form = BookForm(instance=book)
    return render(request, 'bookmodule/lab10_p2_form.html', {'form': form, 'action': 'Edit Book'})

def lab9_part2_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books.lab9_part2.listbooks')
# ================= Lab 11 - Task 1 (Student CRUD) =================
@login_required
def lab11_t1_list(request):
    students = Student.objects.all()
    return render(request, 'bookmodule/lab11_t1_list.html', {'students': students})

@login_required
def lab11_t1_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.t1_list')
    else:
        form = StudentForm()
    return render(request, 'bookmodule/lab11_form.html', {'form': form, 'title': 'Add Student (Task 1)'})

@login_required
def lab11_t1_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.t1_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'bookmodule/lab11_form.html', {'form': form, 'title': 'Edit Student (Task 1)'})

@login_required
def lab11_t1_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('books.lab11.t1_list')


# ================= Lab 11 - Task 2 (Student2 M2M CRUD) =================
@login_required
def lab11_t2_list(request):
    students = Student2.objects.all()
    return render(request, 'bookmodule/lab11_t2_list.html', {'students': students})

@login_required
def lab11_t2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.t2_list')
    else:
        form = Student2Form()
    return render(request, 'bookmodule/lab11_form.html', {'form': form, 'title': 'Add Student (Task 2 - M2M)'})

@login_required
def lab11_t2_edit(request, id):
    student = get_object_or_404(Student2, id=id)
    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.t2_list')
    else:
        form = Student2Form(instance=student)
    return render(request, 'bookmodule/lab11_form.html', {'form': form, 'title': 'Edit Student (Task 2 - M2M)'})

@login_required
def lab11_t2_delete(request, id):
    student = get_object_or_404(Student2, id=id)
    student.delete()
    return redirect('books.lab11.t2_list')


# ================= Lab 11 - Task 3 (Images Upload) =================
@login_required
def lab11_t3_list(request):
    items = Gallery.objects.all()
    return render(request, 'bookmodule/lab11_t3_list.html', {'items': items})

@login_required
def lab11_t3_add(request):
    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.t3_list')
    else:
        form = GalleryForm()
    return render(request, 'bookmodule/lab11_t3_form.html', {'form': form})