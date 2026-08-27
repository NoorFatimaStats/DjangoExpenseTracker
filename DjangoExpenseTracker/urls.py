from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [

    # Dashboard
    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # Admin
    path(
        'admin/',
        admin.site.urls
    ),

    # Categories
    path(
        'categories/',
        views.categories,
        name='categories'
    ),

    # Expenses
    path(
        'expenses/',
        views.expenses,
        name='expenses'
    ),

    # Category Edit
    path(
        'categories/edit/<int:id>/',
        views.edit_category,
        name='edit_category'
    ),

    # Category Delete
    path(
        'categories/delete/<int:id>/',
        views.delete_category,
        name='delete_category'
    ),

    # Expense Edit
    path(
        'expenses/edit/<int:id>/',
        views.edit_expense,
        name='edit_expense'
    ),

    # Expense Delete
    path(
        'expenses/delete/<int:id>/',
        views.delete_expense,
        name='delete_expense'
    ),
]