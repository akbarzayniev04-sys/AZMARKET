from django import forms
from .models import Listing


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = (
            "category", "title", "description", "price",
            "image", "location", "phone", "condition"
        )
        labels = {
            "category": "\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f",
            "title": "\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435",
            "description": "\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435",
            "price": "\u0426\u0435\u043d\u0430 (\u0441\u043e\u043c\u043e\u043d\u0438)",
            "image": "\u0424\u043e\u0442\u043e\u0433\u0440\u0430\u0444\u0438\u044f",
            "location": "\u041c\u0435\u0441\u0442\u043e\u043f\u043e\u043b\u043e\u0436\u0435\u043d\u0438\u0435",
            "phone": "\u041d\u043e\u043c\u0435\u0440 \u0442\u0435\u043b\u0435\u0444\u043e\u043d\u0430",
            "condition": "\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435",
        }
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "price": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError(
                "\u0426\u0435\u043d\u0430 \u0434\u043e\u043b\u0436\u043d\u0430 "
                "\u0431\u044b\u0442\u044c \u0431\u043e\u043b\u044c\u0448\u0435 \u043d\u0443\u043b\u044f."
            )
        return price
