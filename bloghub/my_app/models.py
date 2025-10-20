from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Blog(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    companys = models.ManyToManyField('Company')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('blog-detail', kwargs={'blog_id': self.id})

class Interests(models.Model):
    hobby = models.TextField(max_length=200, null=True, blank=True)
    work = models.CharField(max_length=20, null=True, blank=True)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='interests')

class Company(models.Model):
    name = models.CharField(max_length=50)
    position = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('company-detail', kwargs={'pk': self.id})
