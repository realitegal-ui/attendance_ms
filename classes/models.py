from django.db import models
from school_sessions.models import SchoolSession
from django.conf import settings


class SchoolClass(models.Model):
    """Model a Class object"""
    ONE = 'Grade One'
    TWO = 'Grade Two'
    THREE = 'Grade Three'
    FOUR = 'Grade Four'
    FIVE = 'Grade Five'
    SIX = 'Grade Six'
    CLASS_CHOICES = [
        (ONE, 'Grade 1'),
        (TWO, 'Grade 2'),
        (THREE, 'Grade 3'),
        (FOUR, 'Grade 4'),
        (FIVE, 'Grade 5'),
        (SIX, 'Grade 6'),
    ]
    name = models.CharField(max_length=20, choices=CLASS_CHOICES)
    nickname = models.CharField(max_length=15, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = 'School Class'
        verbose_name_plural = 'School Classes'
    
    def __str__(self):
        return self.name
    

class ClassTeacher(models.Model):
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    school_class = models.OneToOneField(SchoolClass, on_delete=models.CASCADE)
    session = models.ForeignKey(SchoolSession, on_delete=models.CASCADE)

