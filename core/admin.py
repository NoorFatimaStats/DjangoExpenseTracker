from django.contrib import admin
from .models import Category, Expense


class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'uuid',
        'created_at',
        'updated_at',
    )


class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        'category',
        'uuid',
        'amount',
        'description',
        'date',
        'created_at',
        'updated_at',
    )


admin.site.register(Category, CategoryAdmin)
admin.site.register(Expense, ExpenseAdmin)