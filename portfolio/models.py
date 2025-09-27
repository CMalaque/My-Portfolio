from django.db import models

class About(models.Model):
    content = models.TextField()

    def __str__(self):
        return "About Section"
    
class Resume(models.Model):
    title = models.CharField(max_length=100, default="CV / Resume")
    file = models.FileField(upload_to="resumes/")

    def __str__(self):
        return self.title

