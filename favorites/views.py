from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from pages.models import Listing
from .models import Favorite

@login_required
def favorite_list(request):
    items = Favorite.objects.filter(user=request.user).select_related("listing", "listing__category")
    return render(request, "favorites/favorite_list.html", {"favorites": items})

@login_required
@require_POST
def toggle_favorite(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id, status="ACTIVE")
    favorite, created = Favorite.objects.get_or_create(user=request.user, listing=listing)
    if not created:
        favorite.delete()
        messages.info(request, "Объявление удалено из избранного.")
    else:
        messages.success(request, "Объявление добавлено в избранное.")
    return redirect("listing_detail", listing_id=listing.pk)
