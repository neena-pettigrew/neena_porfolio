from django.db import models

# Create your models here.
class Project(models.Model):

    title = models.CharField(max_length=200)

    summary = models.CharField(max_length=300)

    category = models.CharField(max_length=100)

    business_problem = models.TextField()

    tools_used = models.TextField()

    key_features = models.TextField()

    contribution = models.TextField()

    challenges = models.TextField()

    lessons_learned = models.TextField()

    image = models.ImageField(
        upload_to='projects/',
        blank=True
    )

    github_link = models.URLField(blank=True)

    demo_link = models.URLField(blank=True)

    def __str__(self):
        return self.title