from django.db import models
class Student(models.Model):
 name=models.CharField(max_length=100)
 attendance=models.FloatField()
 def __str__(self): return self.name
class Marks(models.Model):
 student=models.ForeignKey(Student,on_delete=models.CASCADE)
 math=models.IntegerField()
 science=models.IntegerField()
 english=models.IntegerField()
 result=models.CharField(max_length=10)
