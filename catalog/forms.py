from django import forms
from django.utils import timezone
from .models import Book, Loan

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'year_published',
            'description',
            'total_copies',
            'cover'
        ]

        

        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'title': 'Название книги',
            'author': 'Автор',
            'year_published': 'Год издания',
            'description': 'Аннатация',
            'total_copies': 'Количество копий',
            'cover': 'Обложка'
        }

        

class LoanForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['book'].empty_label = '— Выберите книгу —'

    class Meta:
        model = Loan
        fields = ['book', 'student_name', 'student_group', 'student_number', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'book': 'Книга',
            'student_name': 'Имя студента',
            'student_group': 'Группа студента',
            'student_number': 'Телефон номер студента',
            'due_date': 'Срок возврата',
        }

        
    
    


    

    def clean(self):
        cleaned_data = super().clean()
        book = cleaned_data.get('book')

        if book:
            active_loans = Loan.objects.filter(
                book=book,
                is_returned=False
            ).count()

            if active_loans >= book.total_copies:
                self.add_error(
                    'book',
                    'Все копии этой книги уже выданы.'
                )

        return cleaned_data