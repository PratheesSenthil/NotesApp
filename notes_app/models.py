from django.utils import timezone
from tkinter.constants import CASCADE
from django_mongodb_backend.fields import ObjectIdAutoField
from django.db import models
from django.contrib.auth.hashers import make_password,check_password
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    id = ObjectIdAutoField(primary_key=True)
    date_joined = models.DateTimeField(('date joined'), default=timezone.now)


class Notes(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField()
    date=models.DateTimeField(('date'), default=timezone.now)





