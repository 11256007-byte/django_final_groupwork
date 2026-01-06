
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE)
 role=models.CharField(max_length=10)
 avatar=models.ImageField(upload_to='avatars/',null=True,blank=True)

class Course(models.Model):
 name=models.CharField(max_length=100)
 code=models.CharField(max_length=20)
 teacher=models.ForeignKey(User,on_delete=models.CASCADE)

class Enrollment(models.Model):
 student=models.ForeignKey(User,on_delete=models.CASCADE)
 course=models.ForeignKey(Course,on_delete=models.CASCADE)
 mid_score=models.IntegerField(default=0)
 final_score=models.IntegerField(default=0)

class Comment(models.Model):
 course=models.ForeignKey(Course,on_delete=models.CASCADE)
 user=models.ForeignKey(User,on_delete=models.CASCADE)
 content=models.TextField()
