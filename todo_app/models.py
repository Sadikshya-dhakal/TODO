from django.db import models

# Create your models here.
#if there is any chnage in the models.py file then always run followings:
#python manage.py makemigrations
#python manage.py migrate


class Todo(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self): #to return the  same title of the todo item 
        return self.title 