from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from pages.models import Listing
from .forms import MessageForm
from .models import Conversation

@login_required
def start_conversation(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id, status="ACTIVE")
    if listing.seller_id == request.user.id:
        messages.error(request, "Нельзя написать самому себе.")
        return redirect("listing_detail", listing_id=listing.pk)
    conversation, _ = Conversation.objects.get_or_create(
        listing=listing, buyer=request.user,
        defaults={"seller": listing.seller}
    )
    return redirect("conversation_detail", conversation_id=conversation.pk)

@login_required
def inbox(request):
    conversations = Conversation.objects.filter(
        Q(buyer=request.user) | Q(seller=request.user)
    ).select_related("listing", "buyer", "seller")
    return render(request, "messaging/inbox.html", {"conversations": conversations})

@login_required
def conversation_detail(request, conversation_id):
    conversation = get_object_or_404(
        Conversation.objects.select_related("listing", "buyer", "seller"),
        pk=conversation_id
    )
    if request.user.id not in (conversation.buyer_id, conversation.seller_id):
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    conversation.messages.exclude(sender=request.user).update(is_read=True)
    form = MessageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        msg = form.save(commit=False)
        msg.conversation = conversation
        msg.sender = request.user
        msg.save()
        return redirect("conversation_detail", conversation_id=conversation.pk)
    return render(request, "messaging/conversation.html", {
        "conversation": conversation,
        "messages_list": conversation.messages.select_related("sender"),
        "form": form,
    })
