from django import forms
from tasks.models import Category

class TaskForm(forms.Form):
    title = forms.CharField(label="Title", max_length=255)
    description = forms.CharField(label="Description", max_length=2000, widget=forms.Textarea)
    category = forms.ModelChoiceField(label="Category", queryset=Category.objects.all())

    def clean_title(self):
        cleaned_data = super().clean()
        title = cleaned_data.get("title")
        if title.lower() == "delete":
            raise forms.ValidationError("Title 'delete' запрещён!")
        return title


class TaskSearchForm(forms.Form):
    search = forms.CharField(label="Search", required=False)
    category_id = forms.ModelChoiceField(
        label="Category",
        queryset=Category.objects.all(),
        required=False,
        empty_label="Все категории"
    )
