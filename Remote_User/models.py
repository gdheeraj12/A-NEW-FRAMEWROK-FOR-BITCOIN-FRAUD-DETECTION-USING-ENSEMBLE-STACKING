from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender= models.CharField(max_length=30)
    address= models.CharField(max_length=30)


class fraud_detection_type(models.Model):

    Tid= models.CharField(max_length=300)
    Symbol= models.CharField(max_length=300)
    Name= models.CharField(max_length=300)
    TransAmount= models.CharField(max_length=300)
    Transdate= models.CharField(max_length=300)
    Purchaseddetails= models.CharField(max_length=300)
    Transstatus= models.CharField(max_length=300)
    Prediction= models.CharField(max_length=300)



class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



