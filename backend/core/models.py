from django.db import models
from django.conf import settings
class Order(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
 items=models.JSONField()
 total=models.DecimalField(max_digits=10,decimal_places=2)
 address=models.TextField()
 status=models.CharField(max_length=30,default='pending')
 created=models.DateTimeField(auto_now_add=True)
class Review(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
 product=models.IntegerField()
 rating=models.PositiveSmallIntegerField()
 comment=models.TextField()
