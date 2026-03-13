from django.db import models

class Survey(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    street = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    survey_date = models.DateField()
    liked_most = models.TextField()
    interest_source = models.CharField(max_length=100)
    recommendation = models.CharField(max_length=50)
    comments = models.TextField(blank=True)
    user_id = models.CharField(max_length=100, default='guest')
