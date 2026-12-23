
from django.contrib import admin
from .models import Category, Ticket


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'priority', 'reporter', 'created_at')
    list_filter = ('priority', 'category', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('-created_at',)
