from django.db import models
from django.core.validators import MaxValueValidator

class Discipline(models.Model) : #класс дисциплин
    discipline = models.CharField(max_length=40, unique=True)

class Teacher(models.Model) :
    name = models.CharField(max_length=30) #имя
    surname = models.CharField(max_length=40) #фамилия
    patronymic = models.CharField(max_length=40) #отчетсво
    discipline = models.ForeignKey(Discipline, on_delete=models.SET_NULL, null=True) #учебная дисциплина/предмет

class Student(models.Model) :
    name = models.CharField(max_length=30) #имя
    surname = models.CharField(max_length=40) #фамилия
    patronymic = models.CharField(max_length=40) #отчетсво
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(99, 'не может быть больше 99 лет')]) #возраст
    estimation = models.PositiveSmallIntegerField(validators=[MaxValueValidator(5, 'не может быть больше 5')])

class ClassRoom(models.Model) :
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='students')
    student = models.ForeignKey(Student, on_delete=models.CASCADE)