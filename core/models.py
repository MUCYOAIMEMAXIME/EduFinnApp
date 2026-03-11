from django.db import models

class Testing(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # automatically stores creation date and time

    def __str__(self):
        return self.name