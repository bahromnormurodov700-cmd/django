from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomUser(AbstractUser):
    phone=models.CharField(max_length=15)



class Profile(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE,related_name='profile')
    age=models.IntegerField(blank=True,null=True)
    avatar=models.ImageField(upload_to='profile',blank=True,null=True)
    bio=models.TextField(blank=True,null=True)


