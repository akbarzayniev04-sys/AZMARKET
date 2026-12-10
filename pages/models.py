from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Listing(models.Model):

    PLAN_CHOICES = [
        ('STANDARD', 'Standard'),
        ('PRO', 'Pro'),
        ('VIP', 'VIP'),
    ]

    CONDITION_CHOICES = [
        ('NEW', 'Новое'),
        ('USED', 'Б/у'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Активно'),
        ('HIDDEN', 'Скрыто'),
        ('SOLD', 'Продано'),
    ]

    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='listings'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='listings'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)

    image = models.ImageField(
        upload_to='listings/',
        blank=True,
        null=True
    )

    location = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)

    condition = models.CharField(
        max_length=10,
        choices=CONDITION_CHOICES,
        default='NEW'
    )

    plan = models.CharField(
        max_length=10,
        choices=PLAN_CHOICES,
        default='STANDARD'
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
