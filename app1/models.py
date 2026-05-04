from django.db import models

# Create your models here.
class userdetails(models.Model):
    name=models.CharField(max_length=30)
    addres=models.CharField(max_length=50)

    def __str__ (self):
        return self.name+" from "+self.addres

    