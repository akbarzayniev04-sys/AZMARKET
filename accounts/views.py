from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.models import User
from .forms import RegisterForm, ProfileForm
from .models import Profile

def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        Profile.objects.get_or_create(user=user)
        login(request, user)
        messages.success(request, "??????? ??????.")
        return redirect("home")
    return render(request, "accounts/register.html", {"form": form})

def profile(request, username=None):
    if username is None and not request.user.is_authenticated:
        return redirect("login")
    target = get_object_or_404(User, username=username) if username else request.user
    profile_obj, _ = Profile.objects.get_or_create(user=target)
    listings = target.listings.filter(status="ACTIVE").order_by("-created_at")
    return render(request, "accounts/profile.html", {
        "profile_user": target,
        "profile": profile_obj,
        "listings": listings,
    })

@login_required
def edit_profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile_obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "??????? ????????.")
        return redirect("my_profile")
    return render(request, "accounts/edit_profile.html", {"form": form})
