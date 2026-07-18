from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Receipe(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.SET_NULL, null = True, blank = True )
    Receipe_Name = models.CharField(max_length = 100)
    Receipe_Descriptions = models.TextField()
    Receipe_Image = models.ImageField(upload_to= "receipe")

class CU(AbstractUser):
    Phone_Number = models.CharField(max_length = 10)
    Bio = models.TextField()
    Profile_picture =  models.ImageField(upload_to = 'profile')
