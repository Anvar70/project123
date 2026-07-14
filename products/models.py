from django.db import models

# Create your models here.
class ProductsModel(models.Model):
    name = models.CharField(max_length=255, null=False)
    description = models.TextField()
    price = models.PositiveIntegerField(null=False, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name