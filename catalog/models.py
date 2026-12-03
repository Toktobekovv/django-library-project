from datetime import timedelta
from django.db import models
from django.utils import timezone


def default_due_date():
    return timezone.localdate() + timedelta(days=14)


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    year_published = models.IntegerField()
    description = models.TextField(blank=True)
    total_copies = models.IntegerField(default=1)
    cover = models.ImageField(
        upload_to='book_covers/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f'{self.title} - {self.author} - {self.year_published}'

    @property
    def available_copies(self):
        issued_count = Loan.objects.filter(
            book=self,
            is_returned=False
        ).count()
        return self.total_copies - issued_count


class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)
    student_group = models.CharField(max_length=30, default='')
    student_number = models.CharField(max_length=30, default='')
    issued_at = models.DateField(auto_now_add=True)
    due_date = models.DateField(default=default_due_date)
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.student_name} - {self.book.title} - {self.issued_at}'