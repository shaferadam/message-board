from django.db import models

class Post(models.Model):
    text = models.TextField()

    def __str__(self):
        return self.text[:50]
        #Returns the first 50 chars of text in the Post object

# Create your models here.
