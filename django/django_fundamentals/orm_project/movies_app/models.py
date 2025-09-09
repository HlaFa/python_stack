from django.db import models

# Create your models here.
class Movei(models.Model):
    name=models.CharField(max_length=45)
    img=models.TextField()
    desc=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"<Movie object: {self.name} ({self.id})>"  