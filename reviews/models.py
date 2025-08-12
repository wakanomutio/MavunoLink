from django.db import models
from django.contrib.auth.models import User

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Who posted the review
    product_name = models.CharField(max_length=255)           # Name of the product
    rating = models.PositiveIntegerField(default=1)           # 1 to 5 stars, for example
    comment = models.TextField()                              # The review text
    created_at = models.DateTimeField(auto_now_add=True)      # Auto set on creation

    def __str__(self):
        return f"{self.product_name} - {self.rating}⭐ by {self.user.username}"
