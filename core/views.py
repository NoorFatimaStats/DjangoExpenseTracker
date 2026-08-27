from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import Category, Expense


# Dashboard
def dashboard(request):

    total_categories = Category.objects.count()

    total_expenses = Expense.objects.count()

    total_amount = Expense.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0

    recent_expenses = Expense.objects.select_related(
        'category'
    ).order_by('-id')[:5]

    dashboard_categories = Category.objects.order_by('-id')[:5]

    return render(request, 'dashboard.html', {
        'total_categories': total_categories,
        'total_expenses': total_expenses,
        'total_amount': total_amount,
        'recent_expenses': recent_expenses,
        'dashboard_categories': dashboard_categories,
    })


# Categories
def categories(request):

    categories = Category.objects.all()

    return render(request, 'categories.html', {
        'categories': categories
    })


# Expenses
def expenses(request):

    expenses = Expense.objects.all()

    return render(request, 'expenses.html', {
        'expenses': expenses
    })


# Category Edit
def edit_category(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':

        category.name = request.POST.get('name')
        category.save()

        return redirect('categories')

    return render(request, 'edit_category.html', {
        'category': category
    })


# Category Delete
def delete_category(request, id):

    category = get_object_or_404(Category, id=id)

    category.delete()

    return redirect('categories')


# Expense Edit
def edit_expense(request, id):

    expense = get_object_or_404(Expense, id=id)

    if request.method == 'POST':

        expense.category_id = request.POST.get('category')
        expense.amount = request.POST.get('amount')
        expense.description = request.POST.get('description')
        expense.date = request.POST.get('date')

        expense.save()

        return redirect('expenses')

    categories = Category.objects.all()

    return render(request, 'edit_expense.html', {
        'expense': expense,
        'categories': categories
    })



# Expense Delete
def delete_expense(request, id):

    expense = get_object_or_404(Expense, id=id)

    expense.delete()

    return redirect('expenses')