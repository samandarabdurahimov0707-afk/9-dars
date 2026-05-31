from django.db import models

class Course(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    full_name=models.CharField(max_length=120)
    age=models.PositiveIntegerField()
    photo=models.ImageField(upload_to='students/', blank=True, null=True)
    course=models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.full_name


