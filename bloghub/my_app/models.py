from django.db import models
from django.urls import reverse

class Blog(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('blog-detail', kwargs={'blog_id': self.id})
