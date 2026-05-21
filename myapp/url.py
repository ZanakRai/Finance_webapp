from django.urls import path
from .views import DashboardView,TransactionView,ShowTransactionDetails,GoalTargetView,DeleteTransaction,UpdateTransactionView,SearchBYDateView,MonthlySummaryView,DailySummaryView,HomeView

urlpatterns=[
        
        path("dashboard/",DashboardView.as_view(),name="dashboard"),
        path("",HomeView,name="home"),
        path("transaction/add/",TransactionView.as_view(),name="transaction"),
        path("transaction/detail/",ShowTransactionDetails.as_view(),name="TransactionDetail"),
        path("future/plan/",GoalTargetView.as_view(),name="futureplan"),
        path("delete_transaction/<slug:slug>/",DeleteTransaction,name="delete_transaction"),
        path("update_transaction/<slug:slug>/",UpdateTransactionView,name="update_transaction"),
        path("monthly_summary/",MonthlySummaryView.as_view(),name="monthly_summary"),
        path("daily_summary/",DailySummaryView.as_view(),name="daily_summary"),
        path("search_by_date/",SearchBYDateView,name="search_by_date"),

]