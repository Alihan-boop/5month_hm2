from django.contrib import admin
from .models import Author, Book


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'birth_year', 'books_count']
    list_filter = ['birth_year']
    search_fields = ['name']
    ordering = ['name']
    
    def books_count(self, obj):
        return obj.books.count()
    books_count.short_description = 'Количество книг'


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'publication_year']
    list_filter = ['publication_year', 'author']
    search_fields = ['title', 'author__name']
    ordering = ['title']
    autocomplete_fields = ['author']
