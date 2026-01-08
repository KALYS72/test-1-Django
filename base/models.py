from django.db import models

class Todo(models.Model):
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    text = models.CharField(max_length=255, blank=False)

    def __str__(self):
        return self.text