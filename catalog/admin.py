from django.contrib import admin
from .models import Book, Loan
# Register your models here.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year_published', 'total_copies')
    search_fields = ('title', 'author')


admin.site.register(Loan)

