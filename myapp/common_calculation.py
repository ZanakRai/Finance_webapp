
from django.db.models import Sum
import calendar
from .models import Transaction,TargetGoal

def calculation(transactions):
    income=transactions.filter(transaction_type='Income').aggregate(total=Sum("amount"))["total"] or 0
    expense=transactions.filter(transaction_type="Expense").aggregate(total=Sum("amount"))["total"] or 0
    saving=income-expense

    if saving>=0:
        saving=saving
    else:
        saving=0
    
    months=[{"value":i,"name":calendar.month_name[i]} for i in range(1,13)]
    summary={
        "income":income,
        "expense":expense,
        "saving":saving,
        "months":months
    }
    return summary


def future_plan(user):
    transactions=Transaction.objects.filter(user=user)
    plans=TargetGoal.objects.filter(user=user)
    summary=calculation(transactions=transactions)

    
    saving=summary.get("saving")

    remaining_saving=saving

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

    result={
        "plans_achived":plan_achived
    }

    return result
