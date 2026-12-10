from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Listing, Category
from .forms import ListingForm

def home(request):
    categories = Category.objects.all().order_by("name")
    listings = Listing.objects.filter(status="ACTIVE").select_related(
        "category", "seller"
    ).order_by("-created_at")

    query = request.GET.get("q", "").strip()
    if query:
        listings = listings.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(location__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, "pages/home.html", {
        "categories": categories,
        "vip_listings": listings.filter(plan="VIP"),
        "new_listings": listings.exclude(plan="VIP"),
        "query": query,
    })

def listing_detail(request, listing_id):
    listing = get_object_or_404(
        Listing.objects.select_related("category", "seller"),
        id=listing_id,
        status="ACTIVE"
    )
    is_favorite = False
    if request.user.is_authenticated:
        from favorites.models import Favorite
        is_favorite = Favorite.objects.filter(
            user=request.user, listing=listing
        ).exists()

    return render(request, "pages/listing_detail.html", {
        "listing": listing,
        "is_favorite": is_favorite,
    })

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    listings = Listing.objects.filter(
        category=category, status="ACTIVE"
    ).select_related("seller").order_by("-created_at")
    return render(request, "pages/category_detail.html", {
        "category": category,
        "listings": listings,
    })

@login_required
def listing_create(request):
    form = ListingForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        listing = form.save(commit=False)
        listing.seller = request.user
        listing.save()
        messages.success(request, "\u041e\u0431\u044a\u044f\u0432\u043b\u0435\u043d\u0438\u0435 \u0443\u0441\u043f\u0435\u0448\u043d\u043e \u043e\u043f\u0443\u0431\u043b\u0438\u043a\u043e\u0432\u0430\u043d\u043e.")
        return redirect("listing_detail", listing_id=listing.pk)
    return render(request, "pages/listing_form.html", {
        "form": form, "page_title": "\u0420\u0430\u0437\u043c\u0435\u0441\u0442\u0438\u0442\u044c \u043e\u0431\u044a\u044f\u0432\u043b\u0435\u043d\u0438\u0435"
    })

@login_required
def listing_update(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id, seller=request.user)
    form = ListingForm(
        request.POST or None, request.FILES or None, instance=listing
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "\u041e\u0431\u044a\u044f\u0432\u043b\u0435\u043d\u0438\u0435 \u043e\u0431\u043d\u043e\u0432\u043b\u0435\u043d\u043e.")
        return redirect("listing_detail", listing_id=listing.pk)
    return render(request, "pages/listing_form.html", {
        "form": form, "page_title": "\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u043e\u0431\u044a\u044f\u0432\u043b\u0435\u043d\u0438\u0435"
    })

@login_required
@require_POST
def listing_delete(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id, seller=request.user)
    listing.delete()
    messages.success(request, "\u041e\u0431\u044a\u044f\u0432\u043b\u0435\u043d\u0438\u0435 \u0443\u0434\u0430\u043b\u0435\u043d\u043e.")
    return redirect("home")
