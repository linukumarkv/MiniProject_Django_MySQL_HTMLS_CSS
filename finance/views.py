from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Transaction, Category

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

@login_required
def dashboard(request):
    # Fetch user-specific data 
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')
    
    # Financial Calculations 
    total_income = transactions.filter(type='INCOME').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expenses =   transactions.filter(type='EXPENSE').aggregate(Sum('amount'))['amount__sum'] or 0
    net_balance = total_income - total_expenses 
    
    # Calculate percentage of income spent 
    spending_percent = (total_expenses / total_income * 100)    if total_income > 0 else 0

    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'net_balance': net_balance,
        'recent_transactions': transactions[:10], # Last 10 items 
        'spending_percent': spending_percent,
    }
    return render(request, 'finance/dashboard.html', context)

@login_required
def delete_transaction(request, pk):
    # One-click removal 
    transaction = Transaction.objects.get(id=pk, user=request.user)
    transaction.delete()
    return redirect('dashboard')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save() # Saves the new user to MySQL [cite: 22]
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now login.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'finance/register.html', {'form': form})