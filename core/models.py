from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField()
    director = models.CharField()
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=10, decimal_places=2)
    description  = models.TextField()
    genre = models.CharField(choices={
        ("HORROR", "Ujis kinolar"),
        ("DRAMAN", "Darama kinolar"),
        ("COMEDIA", "Comeda kinolar"),
        ("ROMANTIC", "Romantic kinolar"),
    }, default="IT")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Movie"
        verbose_name_plural = "Movies"
    
