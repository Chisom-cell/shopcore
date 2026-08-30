from django.db import models

# Create your models here.
from django.db import models
import uuid

# Create your models here.
class product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=80)
    description = models.TextField()
    order = models.PositiveIntegerField(
        default=0, null =True, blank=True,
        help_text = "The order in which the product should be displayed"
    )
    price = models.DecimalField(max_digits =10, decimal_places = 2, default=100.00)
    is_active = models.BooleanField(default=True) 
    in_sale = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    date_joined = models.DateTimeField(auto_now=True)
    email = models.EmailField()
    
    
    def __str__(self):
        return self.name