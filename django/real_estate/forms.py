import re

from django import forms

from .models import Listing


class ListingForm(forms.ModelForm):
    phone = forms.CharField(label="شماره موبایل", max_length=11)

    class Meta:
        model = Listing
        fields = ["title", "city", "neighborhood", "type", "price", "area",
                  "rooms", "baths", "year", "description"]

    def clean_phone(self):
        phone = re.sub(r"[\s-]", "", self.cleaned_data["phone"])
        phone = phone.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789"))
        if not re.fullmatch(r"09\d{9}", phone):
            raise forms.ValidationError("شماره موبایل معتبر وارد کنید (مثل 09123456789).")
        return phone

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError("قیمت باید بیشتر از صفر باشد.")
        return price

    def clean_area(self):
        area = self.cleaned_data["area"]
        if area <= 0:
            raise forms.ValidationError("متراژ باید بیشتر از صفر باشد.")
        return area

    def clean_description(self):
        description = (self.cleaned_data.get("description") or "").strip()
        if len(description) < 20:
            raise forms.ValidationError("توضیحات را کامل‌تر بنویسید (حداقل ۲۰ حرف).")
        return description
