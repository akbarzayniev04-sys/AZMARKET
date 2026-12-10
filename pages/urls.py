from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("listing/add/", views.listing_create, name="listing_create"),
    path("listing/<int:listing_id>/", views.listing_detail, name="listing_detail"),
    path("listing/<int:listing_id>/edit/", views.listing_update, name="listing_update"),
    path("listing/<int:listing_id>/delete/", views.listing_delete, name="listing_delete"),
    path("category/<int:category_id>/", views.category_detail, name="category_detail"),
]
