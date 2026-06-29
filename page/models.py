from django.db import models

# Create your models here.

class News(models.Model):
    title=models.CharField(max_length=300)
    content=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)



    def __str__(self):
        return f"{self.title}         id:{self.id}        time:{self.created_at}"


class Course(models.Model):
    title=models.CharField(max_length=300)
    price=models.IntegerField()

class Group(models.Model):
    course_id=models.ForeignKey(Course,on_delete=models.CASCADE)
    title=models.CharField(max_length=300)
    student_count=models.IntegerField()
