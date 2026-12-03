from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Loan
from django.db.models import Q
from .forms import BookForm, LoanForm
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
# Create your views here.


def book_list(request):
    query = request.GET.get('q', '').strip()
    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(title__icontains=query)|
            Q(author__icontains=query)
        )

    return render(
        request,
        'catalog/book_list.html',
        {'books': books, 'query': query}
    )

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'catalog/book_detail.html', {'book': book})

@staff_member_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'catalog/book_form.html', {'form': form})


@staff_member_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()
            return redirect('book_list')

    else:
        form = BookForm(instance=book)

    return render(request, 'catalog/book_form.html', {'form': form})


@staff_member_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        active_loan_exists = Loan.objects.filter(
            book=book,
            is_returned=False
        ).exists()

        if active_loan_exists:
            messages.error(
                request,
                'Невозможно удалить книгу, так как есть активные займы.'
            )
            return redirect('book_list')

        book.delete()
        return redirect('book_list')

    return redirect('book_list')

@staff_member_required
def loan_create(request):
    if request.method == 'POST':
        form = LoanForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('book_list')

    else:
        form = LoanForm()

    return render(request, 'catalog/loan_form.html', {'form': form})

@staff_member_required
def loan_list(request):
    loans = Loan.objects.filter(is_returned=False)
    return render(request, 'catalog/loan_list.html', {'loans': loans})

@staff_member_required
def loan_return(request, pk):
    loan = get_object_or_404(Loan, pk=pk)

    if request.method == 'POST':
        loan.is_returned = True
        loan.save()
        return redirect('loan_list')

    return redirect('loan_list')