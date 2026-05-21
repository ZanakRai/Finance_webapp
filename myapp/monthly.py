from django.db.models import Sum
from .models import Transaction
import calendar


def get_monthly_summary(user,year,month):
    transactions=Transaction.objects.filter(user=user,
                                            date__year=year,
                                            date__month=month)
    

    monthly_income=transactions.filter(transaction_type="Income").aggregate(total_income=Sum("amount"))["total_income"] or 0
    monthly_expense=transactions.filter(transaction_type="Expense").aggregate(total_expense=Sum("amount"))["total_expense"] or 0
    saving=monthly_income-monthly_expense

    if saving>=0:
        saving=saving
    else:
        saving=0
    
    months = [{"value": i, "name": calendar.month_name[i]} for i in range(1, 13)]
    print(months["name"])
    summary={
        "selected_year":year,
        "selected_month":months,
        "monthly_income":monthly_income,
        "monthly_expense":monthly_expense,
        "monthly_saving":saving,
        "months":months

    }

    return summary
    




