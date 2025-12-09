from django.db import models


# Create your models here.
class Log(models.Model):
    service = models.CharField(max_length=100)
    level = models.CharField(max_length=10)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.service} - {self.level}"
