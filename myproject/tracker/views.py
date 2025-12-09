from django.shortcuts import render ,redirect
from .models import Expense   #to connection of modules (models.py)
# Create your views here.()

def home(request):
    if request.method == 'POST':
        title=request.POST.get("title")
        amount=request.POST.get("amount")
        Expense.objects.create(title=title,amount=amount)
        return redirect('home')
    
    expenses = Expense.objects.all()
    total=sum(e.amount for e in expenses)

    return render(request, 'home.html',{
        'expenses':expenses,
        'total':total
    })