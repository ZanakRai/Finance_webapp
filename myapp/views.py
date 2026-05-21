from django.shortcuts import render,redirect
from django.views import View
from .forms import TransactionForm,TargetGoalForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Transaction,TargetGoal
from django.db.models import Sum
from django.utils.timezone import now
import calendar
from datetime import datetime
from .common_calculation import calculation,future_plan
from django.core.paginator import Paginator

def HomeView(request):
    return render(request,"myapp/home.html",context={})
   
class DashboardView(LoginRequiredMixin,View):
    
    def get(self,request):
        user=request.user
        
        all_transactions=Transaction.objects.filter(user=user)
        total_summary=calculation(transactions=all_transactions)
        
        plans=TargetGoal.objects.filter(user=request.user)
               
        remaining_saving=total_summary.get("saving")
        plan_achived=[]
        for plan in plans:
            if remaining_saving>=plan.target_amount:
                plan_achived.append({'plan':plan,'achived':100})
                remaining_saving-=plan.target_amount
            elif remaining_saving>=0:
                achived=(remaining_saving/plan.target_amount)*100
                plan_achived.append({"plan":plan,"achived":achived})
                remaining_saving=0

            else:
                plan_achived.append({"plan":plan,"achived":0})
        context={
            
            'months':total_summary.get("months"),
            'transactions':True,
            'plans':plans,
            'total_income':total_summary.get("income"),
            'total_expense':total_summary.get("expense"),
            'net_saving':total_summary.get("saving"),
            "plan_achived":plan_achived
        }

        return render(request,"myapp/dashboard.html",context)
    

def UpdateTransactionView(request,slug):
    transaction=Transaction.objects.get(slug=slug)
    if request.method=="POST":
        form=TransactionForm(request.POST,instance=transaction)
        if form.is_valid():
            form.save()
            return redirect("TransactionDetail")
    else:
        form=TransactionForm(instance=transaction)
    
    return render (request,"myapp/update.html",{"form":form})
    

class TransactionUpdateView(LoginRequiredMixin,View):
    def get(self,request,slug):
        transaction=Transaction.objects.get(slug=slug)
        form=TransactionForm(instance=transaction)
        return render (request,"myapp/register.html",{"form":form})
    
    def post(self,request,id):
        transaction=Transaction.objects.get(id=id)
        form=TransactionForm(request.POST,instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
        return render (request,"myapp/update.html")

def DeleteTransaction(request,slug):
    transaction=Transaction.objects.get(slug=slug)
    transaction.delete()  
    return redirect("TransactionDetail")

class TransactionView(LoginRequiredMixin,View):
    def get(self,request):
        form=TransactionForm()
        return render(request,'myapp/transaction.html',{'form':form})
    
    def post(self,request):
        user=request.user
        form=TransactionForm(request.POST)
        if form.is_valid():
            transcation=form.save(commit=False)
            transcation.user=user
            transcation.save()
            return redirect("TransactionDetail")
        else:
            messages.error(request,"Invalid data")

        return render(request,'myapp/transaction.html',{'form':form})
    

class ShowTransactionDetails(LoginRequiredMixin,View):
    def get(self,request):
        transactions=Transaction.objects.filter(user=request.user).order_by("-date")
        paginator=Paginator(transactions,5)
        page_number=request.GET.get("page")
        page_obj=paginator.get_page(page_number)
    
        return render (request,"myapp/transactiondetails.html",{
            "page_obj":page_obj
        })


class GoalTargetView(LoginRequiredMixin,View):
    def get(self,request):
        form=TargetGoalForm()
        return render (request,'myapp/target.html',{'form':form})
    
    def post(self,request):
        form=TargetGoalForm(request.POST)
        if form.is_valid():
            transaction=form.save(commit=False)
            transaction.user=request.user
            transaction.save()
            return redirect('dashboard')
        return render (request,"myapp/target.html",{"form":form})

class MonthlySummaryView(LoginRequiredMixin,View):
    def get(self,request):
        user=request.user
        today=now().date()
        
        month=request.GET.get("month")
        year=request.GET.get("year")
        
        if month and year:
            month = int(month)
            year = int(year)
            monthly_transactions = Transaction.objects.filter(user=user,date__month=month, date__year=year)
            monthly_summary = calculation(transactions=monthly_transactions)
        else:
            monthly_summary = {"income": 0, "expense": 0, "saving": 0}

        result=future_plan(user=user)
        print(result)
        
        
        context={
            "monthly_transactions":True,
            "months":monthly_summary.get("months"),
            "year":year,
            "month":calendar.month_name[month],
            "selected_year":year,
            "selected_month":month,
            "monthly_income":monthly_summary.get("income"),
            "monthly_expense":monthly_summary.get("expense"),
            "monthly_saving":monthly_summary.get("saving"),
            "plan_achived":result.get("plans_achived")

        }

        return render(request,"myapp/dashboard.html",context)
    

class DailySummaryView(LoginRequiredMixin,View):
    def get(self,request):
        today=now().date()
        date_str=request.GET.get("date")
        date = datetime.strptime(date_str, "%Y-%m-%d").date() if date_str else today
        if date:
            daily_transactions = Transaction.objects.filter(user=request.user,date=date)
            daily_summary = calculation(transactions=daily_transactions)
        else:
            daily_summary = {"income": 0, "expense": 0, "saving": 0}

        result=future_plan(user=request.user)

       
        context={
            "date":date,
            "months":daily_summary.get("months"),
            "daily_transactions":True,
            "daily_income":daily_summary.get("income"),
            "daily_expense":daily_summary.get("expense"),
            "daily_saving":daily_summary.get("saving"),
            "plan_achived":result.get("plans_achived")
        }
        return render(request,"myapp/dashboard.html",context)



def SearchBYDateView(request):
    date_str=request.GET.get("date")
    today=now().date()
    date=datetime.strptime(date_str,"%Y-%m-%d").date() if date_str else today

    transactions=Transaction.objects.filter(user=request.user,date=date)
    paginator=Paginator(transactions,6)
    page_number=request.GET.get("page")
    page_obj=paginator.get_page(page_number)

    return render(request, "myapp/transactiondetails.html",{"page_obj":page_obj})



def export_transaction(request):
    user_transaction=Transaction.objects.filter(user=request.user)

        

