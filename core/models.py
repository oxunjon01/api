from django.db import models

# Create your models here.

class Book(models.Model):
    class MUQOVA(models.TextChoices):

        ('Qattiq','Qattiq muqova')
        ('orta','orta muqova')
        ('yupqa','yupqa muqova')

    name = models.CharField(max_length=255)
    img = models.ImageField(upload_to='books/img')
    file = models.FileField()
    muqova = models.CharField(max_length=15,choices=MUQOVA,default='yupqa')
    rating = models.DateField(null=True,blank=True)
    book__year = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)