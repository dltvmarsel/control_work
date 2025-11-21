from django.db import models

class Category(models.Model):
    name = models.CharField(max_length= 255, null=True, blank=True)

    def __str__(self):
        return f"{self.name}"


class Task(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} - {self.description} - {self.category}"

