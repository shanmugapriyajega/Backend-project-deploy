from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class dress_categoryTable(models.Model):
    categoryname=models.CharField(max_length=300)
    def __str__(self):
        return self.categoryname
class dress_Table(models.Model):
    id=models.AutoField(primary_key=True)
    dressname=models.CharField(max_length=200)
    dressprice=models.CharField(max_length=100)
    dressimg=models.URLField()
    dresscategory=models.ForeignKey(dress_categoryTable,on_delete=models.CASCADE)
    def __str__(self):
        return self.dressname
class otherdetails(AbstractUser):
    user_address=models.CharField(max_length=300)
    user_phoneno=models.IntegerField()
    def __str__(self):
        return self.username
