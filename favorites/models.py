from django.conf import settings
from django.db import models
from pages.models import Listing

class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="favorited_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("user", "listing"), name="unique_user_favorite_listing")]
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.user} — {self.listing}"
