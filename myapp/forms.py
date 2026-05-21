from django import forms
from .models import Transaction,TargetGoal




class TransactionForm(forms.ModelForm):
    class Meta:
        model=Transaction
        fields=['title','amount','transaction_type','category','date']

class TargetGoalForm(forms.ModelForm):
    class Meta:
        model=TargetGoal
        fields=['goal_name','target_amount']



    