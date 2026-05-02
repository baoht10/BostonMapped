from django.db import models

class Report(models.Model):
    POS_CHOICES = [
        ('PROBLEM', 'Problem'),
        ('SOLUTION', 'Solution'),
        ('OTHER', 'Other'),
    ]
    CATEGORY_CHOICES = [
        ('CLIMATE', 'Climate'),
        ('SOCIAL', 'Social'),
        ('TRANSPORTATION', 'Transportation'),
        ('INFRASTRUCTURE', 'Infrastructure'),
        ('OTHER', 'Other'),
    ]
    
    title = models.CharField(max_length=100)
    pos = models.CharField(max_length=10, choices=POS_CHOICES, default="Problem")
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="Climate")
    description = models.TextField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category}: {self.title}"


class Post(models.Model):
    related_report = models.ForeignKey(Report, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
