from .models import Item, Category
from django import forms

INPUT_CLASSES = 'w-full border border-gray-300 rounded px-3 py-2'

class NewItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('name', 'description', 'price', 'category', 'image')
        widgets = {
            'name': forms.TextInput(attrs={'class': INPUT_CLASSES}),
            'description': forms.Textarea(attrs={'class': INPUT_CLASSES, 'rows': 4}),
            'price': forms.NumberInput(attrs={'class': INPUT_CLASSES}),
            'category': forms.Select(attrs={'class': INPUT_CLASSES}),
            'image': forms.ClearableFileInput(attrs={'class': INPUT_CLASSES}),
        }


class EditItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('name', 'description', 'price', 'image', 'is_sold')
        widgets = {
            'name': forms.TextInput(attrs={'class': INPUT_CLASSES}),
            'description': forms.Textarea(attrs={'class': INPUT_CLASSES, 'rows': 4}),
            'price': forms.NumberInput(attrs={'class': INPUT_CLASSES}),
            'image': forms.ClearableFileInput(attrs={'class': INPUT_CLASSES}),
            'is_sold': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),   
        }
