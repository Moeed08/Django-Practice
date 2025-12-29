from django.db import models

# Create your models here.
class UserProfile(models.Model):
    username=models.CharField(max_length=150, unique=True)
    email=models.EmailField(unique=True)
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)
    date_joined=models.DateTimeField(null=True,blank=True)
    dob=models.DateField(null=True, blank=True)

    
