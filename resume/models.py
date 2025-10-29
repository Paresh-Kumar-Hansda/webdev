from django.db import models

# Create your models here.
class Student(models.Model):
    """A topic the user is learning about."""
    name = models.CharField(max_length=200)
    uidai = models.CharField(max_length=12)
    pan = models.CharField(max_length=10)
    voter = models.CharField(max_length=10)
    dob = models.DateTimeField(auto_now_add=False) 

'''
    def __str__(self):
        """Return a string representation of the model."""
        return self.text

'''
