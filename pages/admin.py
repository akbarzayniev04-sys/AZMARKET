from django.contrib import admin
from .models import Category, Listing


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'price',
        'category',
        'seller',
        'plan',
        'status',
        'created_at',
    )

    list_filter = ('category', 'plan', 'status', 'condition')
    search_fields = ('title', 'description', 'location', 'phone')
    list_editable = ('plan', 'status')
    ordering = ('-created_at',)