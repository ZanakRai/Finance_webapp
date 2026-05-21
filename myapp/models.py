from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
import uuid


class Transaction(models.Model):
    TRANSACTION_TYPE=[("Income","Income"),
                      ("Expense","Expense")]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    slug=models.SlugField(max_length=200,unique=True)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    transaction_type=models.CharField(choices=TRANSACTION_TYPE)
    category=models.CharField(max_length=100,blank=True)
    date=models.DateField()

    def save(self,*args,**kwargs):
        if not self.slug:
            base_slug=slugify(self.title)
            slug=base_slug

            #keep generating until slug is unique

            while Transaction.objects.filter(slug=slug).exists():
                slug=f"{slug}-{str(uuid.uuid4())[:4]}"

            self.slug=slug

        return super().save(*args,**kwargs)
    
    def __str__(self):
        return self.title
    
class TargetGoal(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    goal_name=models.CharField(max_length=100)
    target_amount=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.goal_name

    




