from django.urls import path
from . views import*

urlpatterns = [
     path('home/',home_views,name='home'),
     path('book_add/',book_add,name='book_add'),
     path('Author_add/',Author_add,name='Author_add'),
     path('Category_add/',Category_add,name='Category_add'),
     path('borrow_book/<int:book_id>',borrow_book,name='borrow_book'),
     path("book/delete/<int:boo_id>",boo_delete,name="book-delete"),
     path("Author/delete/<int:Auth_id>",Auth_delete,name="Author-delete"),
     path("Category/delete/<int:Cat_id>",Cat_delete,name="Category-delete"),
     path('book/edit/<int:books_id>',book_edit,name='book-edit'),
     path('Author/edit/<int:aut_id>',Author_edit,name='Author-edit'),
     path('Category/edit/<int:ca_id>',Category_edit,name='Category-edit'),
     path("signup/",user_signup,name="signup"),
     path("borrowedBooks/",borrowedBooks,name="borrowed_books"),
     path('return/<int:borrow_id>/', return_book, name='return_book'),
     path('logout', logout_view, name='logout'),
     path("dashboard/", user_dashboard, name="dashboard"),
     path("admin-dashboard/", admin_dashboard, name="admin_dashboard"),
     path("returned-books/",returned_books,name="returned_books"),
     path("view_book/<int:book_id>",get_single_book,name="view_book")













    



]