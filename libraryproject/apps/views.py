from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from django.contrib.auth.decorators import user_passes_test

def is_admin(user):
    return user.is_superuser





from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages

def home_views(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔁 ROLE BASED REDIRECT
            if user.is_superuser:
                return redirect("admin_dashboard")
            else:
                return redirect("dashboard")

        else:
            messages.error(request, "Invalid username or password")
            return redirect("home")

    return render(request, "home.html")



from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

def user_signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password1 = request.POST.get("password1")

        if password != password1:
            messages.error(request, "Passwords do not match")
            return redirect("user_signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("user_signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully")
        return redirect("home")

    return render(request, "user_signup.html")






from apps.models import*

from .forms import*


def book_add(request):
    form=BookFrom()
    stus= Book.objects.all()

    if request.method=="POST":
        form=BookFrom(request.POST,request.FILES)
        if form.is_valid():5
        form.save()
        return redirect("book_add")
    return render(request,"Book.html",{"form":form,"data":stus})  
    # return render(request,'home.html')


from .forms import*
@user_passes_test(is_admin)
def Author_add(request):
    form=AuthorFrom()
    stus= Author.objects.all()
    if request.method=="POST":
        form=AuthorFrom(request.POST)
        if form.is_valid():5
        form.save()
        return redirect("Author_add")
    return render(request,"Author.html",{"form":form,"data":stus}) 



from .forms import*
@user_passes_test(is_admin)
def Category_add(request):
    form=CategoryForm()
    stus= Category.objects.all()
    if request.method=="POST":
        form=CategoryForm(request.POST)
        if form.is_valid():5
        form.save()
        return redirect("Category_add")
    return render(request,"Category.html",{"form":form,"data":stus}) 

@user_passes_test(is_admin)
def boo_delete(request,boo_id):
    stud= Book.objects.get(id=boo_id)
    stud.delete()
    return redirect("book_add")

@user_passes_test(is_admin)
def Auth_delete(request,Auth_id):
    print(Auth_id,'Auth_id')
    stud= Author.objects.get(id=Auth_id)
    stud.delete()
    return redirect("Author_add")

@user_passes_test(is_admin)
def Cat_delete(request,Cat_id):
    stud= Category.objects.get(id=Cat_id)
    stud.delete()
    return redirect("Category_add")




@user_passes_test(is_admin)
def book_edit(request,books_id):
    mov = Book.objects.get(id=books_id)
    form = BookFrom(instance=mov)
    if request.method =="POST":
        form = BookFrom(request.POST,request.FILES,instance=mov)
        if form.is_valid():
            form.save()
            return redirect("book_add")
    return render(request, "Book_edit.html",{"form":form})


def get_single_book(request,book_id):
    book = Book.objects.get(id=book_id)
    return render(request, "view_book.html",{"book":book})

@user_passes_test(is_admin)
def Author_edit(request,aut_id):
    mov = Author.objects.get(id=aut_id)
    form = AuthorFrom(instance=mov)
    if request.method =="POST":
        form = AuthorFrom(data=request.POST,instance=mov)
        if form.is_valid():
            form.save()
            return redirect("Author_add")
    return render(request, "Author_edit.html",{"form":form})


@user_passes_test(is_admin)
def Category_edit(request,ca_id):
    mov = Category.objects.get(id=ca_id)
    form = CategoryForm(instance=mov)
    if request.method =="POST":
        form = CategoryForm(data=request.POST,instance=mov)
        if form.is_valid():
            form.save()
            return redirect("Category_add")
    return render(request, "Category_edit.html",{"form":form})


from datetime import date, timedelta
from django.shortcuts import redirect, get_object_or_404

from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from datetime import date, timedelta

def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    # 1️⃣ Check quantity
    if book.quantity <= 0:
        messages.error(request, "Book not available")
        return redirect("book_add")

    # 2️⃣ Check if user already borrowed this book and not returned
    already_borrowed = BorrowBook.objects.filter(
        user=request.user,
        book=book,
        is_returned=False
    ).exists()

    if already_borrowed:
        messages.warning(request, "You already borrowed this book. Return it first.")
        return redirect("book_add")

    # 3️⃣ Borrow
    borrow_period = 10
    BorrowBook.objects.create(
        user=request.user,
        book=book,
        due_date=date.today() + timedelta(days=borrow_period)
    )

    book.quantity -= 1
    book.save()

    messages.success(request, "Book borrowed successfully")
    return redirect("borrowed_books")



from django.contrib.auth.decorators import login_required

@login_required
def borrowedBooks(request):
    if request.user.is_superuser:
        borrowedBooks = BorrowBook.objects.filter(is_returned=False)
    else:
        borrowedBooks = BorrowBook.objects.filter(
            user=request.user,
            is_returned=False
        )

    return render(request, "borrow.html", {"data": borrowedBooks})



from datetime import date
from django.shortcuts import redirect, get_object_or_404

from datetime import date
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from apps.models import BorrowBook


from django.utils import timezone

import datetime
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

def return_book(request, borrow_id):
    borrow = get_object_or_404(BorrowBook, id=borrow_id)

    # STOP double return
    if borrow.is_returned:
        messages.warning(request, "Already returned.")
        return redirect("borrowed_books")

    today = datetime.date.today()

    # 🚨 FORCE DEBUG
    print("TODAY:", today)
    print("DUE:", borrow.due_date)

    borrow.return_date = today
    borrow.is_returned = True

    # 💣 GUARANTEED fine logic
    days_late = (today - borrow.due_date).days

    if days_late > 0:
        print("late")
        borrow.fine_amount = days_late * 10
        borrow.fine_paid = False
        messages.warning(
            request,
            f"Late by {days_late} days. Fine ₹{borrow.fine_amount}"
        )
    else:
        borrow.fine_amount = 0
        borrow.fine_paid = True
        messages.success(request, "Returned on time.")

    borrow.save()

    borrow.book.quantity += 1
    borrow.book.save()

    return redirect("returned_books")


from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect("home")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from apps.models import Book, BorrowBook
from datetime import date

@login_required
def user_dashboard(request):
    user = request.user

    total_books = Book.objects.count()

    borrowed_books = BorrowBook.objects.filter(user=user, is_returned=False)
    borrowed_count = borrowed_books.count()

    overdue_books = borrowed_books.filter(due_date__lt=date.today()).count()
    print(overdue_books)

    total_fine = BorrowBook.objects.filter(
        user=user,
        is_returned=True
    ).aggregate(models.Sum('fine_amount'))['fine_amount__sum'] or 0

    context = {
        "total_books": total_books,
        "borrowed_count": borrowed_count,
        "overdue_books": overdue_books,
        "total_fine": total_fine,
        "borrowed_books": borrowed_books
    }

    return render(request, "user_dashboard.html", context)


from django.contrib.auth.decorators import user_passes_test, login_required
from django.shortcuts import render
from django.db.models import Count
from datetime import date

from apps.models import Book, Author, Category, BorrowBook

def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):

    total_books = Book.objects.count()
    total_authors = Author.objects.count()
    total_categories = Category.objects.count()

    total_borrowed = BorrowBook.objects.filter(is_returned=False).count()
    overdue_books = BorrowBook.objects.filter(
        is_returned=False,
        due_date__lt=date.today()
    ).count()

    total_users = BorrowBook.objects.values('user').distinct().count()

    recent_borrows = BorrowBook.objects.select_related(
        'user', 'book'
    ).order_by('-borrow_date')[:5]

    context = {
        "total_books": total_books,
        "total_authors": total_authors,
        "total_categories": total_categories,
        "total_borrowed": total_borrowed,
        "overdue_books": overdue_books,
        "total_users": total_users,
        "recent_borrows": recent_borrows,
    }

    return render(request, "admin_dashboard.html", context)


def returned_books(request):
    if request.user.is_superuser:
        books = BorrowBook.objects.filter(is_returned=True)
    else:
        books = BorrowBook.objects.filter(
            user=request.user,
            is_returned=True
        )

    return render(request, "returned_books.html", {"books": books})





