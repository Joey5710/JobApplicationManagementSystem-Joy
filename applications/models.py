from django.db import models

# Create your models here.
from django.db import models

class User(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name
class Company(models.Model):
        company_name = models.CharField(max_length=150)
        location = models.CharField(max_length=100)
        email = models.EmailField()
        phone = models.CharField(max_length=20)

        def __str__(self):
            return self.company_name
class Job(models.Model):
        job_title = models.CharField(max_length=150)
        job_description = models.TextField()
        location = models.CharField(max_length=100)
        company = models.ForeignKey(Company, on_delete=models.CASCADE)
        salary = models.DecimalField(max_digits=10, decimal_places=2)
        status = models.CharField(max_length=20, default='Active')

        def __str__(self):
            return self.job_title
class Application(models.Model):
        user = models.ForeignKey(User, on_delete=models.CASCADE)
        job = models.ForeignKey(Job, on_delete=models.CASCADE)
        status = models.CharField(max_length=50)
        date_applied = models.DateField(auto_now_add=True)

        def __str__(self):
            return f"{self.user} - {self.job}"


class Interview(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE)
    interview_date = models.DateField()
    interview_type = models.CharField(max_length=50)
    outcome = models.CharField(max_length=50)

    def __str__(self):
        return f"Interview - {self.application}"
        