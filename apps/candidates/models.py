from django.db import models


class Candidate(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    job_title = models.CharField(max_length=150)

    location = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)
    email = models.EmailField()

    skills = models.TextField()

    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

