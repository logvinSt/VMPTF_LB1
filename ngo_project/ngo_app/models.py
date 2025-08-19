from django.db import models

class Organization(models.Model):
    name = models.CharField(max_length=200)
    volunteers_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class Resource(models.Model):
    organization = models.ForeignKey(Organization, related_name='resources', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.quantity})"

class Project(models.Model):
    organization = models.ForeignKey(Organization, related_name='projects', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name