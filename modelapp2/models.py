from django.db import models

# Create your models here.
class UserINfo(models.Model):
    username = models.CharField(max_length=100, primary_key=True)
    password = models.CharField(max_length=20)
    mobile_no = models.BigIntegerField(unique=True)
    createdat = models.DateField(auto_now=True)

    class Meta:
        db_table = '1234logindb'



