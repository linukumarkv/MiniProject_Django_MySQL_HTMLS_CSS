from django.db import models
from django.contrib.auth.models import User

# Create your database models here.
#For each table create a model class

class Category(models.Model):
      name = models.CharField(max_length=100)

      def __str__(self):
        return self.name

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('INCOME', 'Income'),
        ('EXPENSE', 'Expense'),
    ]

    user     = models.ForeignKey(User, on_delete=models.CASCADE) 
    title    = models.CharField(max_length=200)
    amount   = models.DecimalField(max_digits=10, decimal_places=2)
    type     = models.CharField(max_length=7, choices=TRANSACTION_TYPES) 
    category = models.ForeignKey(Category, on_delete=models.CASCADE) 
    date     = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"


      



