from django.db import models


class Blog(models.Model):
    image = models.ImageField(upload_to='blog_photos/', blank=True, null=True)
    title = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.title