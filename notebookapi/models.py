from django.db import models

# Create your models here.
class Notebook(models.Model):
    model = models.CharField(max_length=120)
    color = models.CharField(max_length=120)
    photo = models.ImageField(upload_to='images')
    price = models.FloatField()

    def __str__(self):
        return self.model

    class Meta:
        verbose_name = "notebook"
        verbose_name_plural = "notebooks"