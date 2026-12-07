from django import forms
from .models import Address, Address2, Product


class CityChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return obj.city


class CityMultipleChoiceField(forms.ModelMultipleChoiceField):
    def label_from_instance(self, obj):
        return obj.city


# ---------------- Task 1: one address per student ----------------
class AddressForm(forms.Form):
    city = forms.CharField(max_length=50, label="City")


class StudentForm(forms.Form):
    name = forms.CharField(max_length=50, label="Name")
    age = forms.IntegerField(min_value=1, max_value=120, label="Age")
    address = CityChoiceField(queryset=Address.objects.all(), label="Address")


# ---------------- Task 2: many-to-many ----------------
class Address2Form(forms.Form):
    city = forms.CharField(max_length=50, label="City")


class Student2Form(forms.Form):
    name = forms.CharField(max_length=50, label="Name")
    age = forms.IntegerField(min_value=1, max_value=120, label="Age")
    addresses = CityMultipleChoiceField(
        queryset=Address2.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        label="Addresses",
    )


# ---------------- Task 3: images ----------------
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'image']