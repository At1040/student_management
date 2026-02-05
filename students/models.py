from django.db import models

# Create your models here.
class students(models.Model):
    student_number = models.PositiveBigIntegerField()
    first_name = models.CharField(max_length= 50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(max_length=120)
    field_of_study = models.CharField(max_length=50)
    gpa = models.FloatField()

    def __str__(self):
        return f"students: {self.first_name},{self.last_name}" 
    